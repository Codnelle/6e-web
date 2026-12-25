// 6th Energy careers mailer. Takes the application form, checks it, emails it with the CV attached.
// It signs in to our own company mailbox (Turbify) and sends from there. Nothing is stored here.
// Settings live in wrangler.jsonc. The mailbox password is the secret SMTP_PASS and never goes in this repo.
import { connect } from 'cloudflare:sockets';

const MAX_CV = 5 * 1024 * 1024;
const TYPES = {
  pdf: { mime: 'application/pdf', sig: [0x25, 0x50, 0x44, 0x46] },
  docx: { mime: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', sig: [0x50, 0x4b, 0x03, 0x04] },
  doc: { mime: 'application/msword', sig: [0xd0, 0xcf, 0x11, 0xe0] },
};
const esc = s => s.replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const line = (f, k, max) => String(typeof f.get(k) === 'string' ? f.get(k) : '').replace(/[\x00-\x1f\x7f]+/g, ' ').trim().slice(0, max);

class Bad extends Error {}

export async function readApplication(form) {
  const a = {
    role: line(form, 'role', 120), name: line(form, 'name', 100), email: line(form, 'email', 200),
    phone: line(form, 'phone', 40), profile: line(form, 'profile', 300), notice: line(form, 'notice', 40),
    note: String(typeof form.get('note') === 'string' ? form.get('note') : '').trim().slice(0, 1500),
  };
  if (!a.role || !a.name || !a.phone || !a.notice) throw new Bad('Please fill in every required field.');
  if (!/^[^\s@<>",;]+@[^\s@<>",;]+\.[^\s@<>",;]{2,}$/.test(a.email)) throw new Bad('Please check your email address.');
  if (a.profile && !/^https?:\/\//i.test(a.profile)) throw new Bad('Please start your profile link with https://');
  if (form.get('consent') !== 'yes') throw new Bad('Please tick the consent box.');
  const cv = form.get('cv');
  if (!cv || typeof cv === 'string' || !cv.size) throw new Bad('Please attach your CV.');
  if (cv.size > MAX_CV) throw new Bad('Your CV is over 5 MB. Please attach a smaller file.');
  const type = TYPES[(cv.name.split('.').pop() || '').toLowerCase()];
  const bytes = new Uint8Array(await cv.arrayBuffer());
  if (!type || !type.sig.every((b, i) => bytes[i] === b)) throw new Bad('Please attach your CV as a PDF or Word file.');
  const filename = cv.name.replace(/[^\p{L}\p{M}\p{N}._ -]+/gu, '_').slice(-100);
  return { ...a, cv: { filename, type: type.mime, bytes } };
}

const b64 = data => { // UTF-8 text or bytes to base64
  const u = typeof data === 'string' ? new TextEncoder().encode(data) : data;
  let out = '';
  for (let i = 0; i < u.length; i += 0x8000) out += String.fromCharCode(...u.subarray(i, i + 0x8000));
  return btoa(out);
};
const wrap = s => s.replace(/.{76}/g, '$&\r\n');
// header text in short encoded words, so names in any script arrive intact
const head = s => /^[\x20-\x7e]{0,60}$/.test(s) && !/["=?]/.test(s) ? s : [...s].reduce((w, c) => {
  if (new TextEncoder().encode(w[w.length - 1] + c).length > 42) w.push(''); w[w.length - 1] += c; return w;
}, ['']).map(w => `=?UTF-8?B?${b64(w)}?=`).join('\r\n ');

export function buildMail(a, env) {
  const rows = [['Role', a.role], ['Name', a.name], ['Email', a.email], ['Phone', a.phone], ['LinkedIn or GitHub', a.profile || 'Not given'],
    ['Notice period', a.notice], ['Why this role', a.note || 'Not given']];
  const text = rows.map(([k, v]) => `${k}: ${v}`).join('\n') + `\n\nCV attached: ${a.cv.filename}\nReply to this email to write to the applicant.`;
  const html = '<table cellpadding="8" style="border-collapse:collapse;font:15px/1.5 Arial,sans-serif;color:#08143f">'
    + rows.map(([k, v]) => `<tr><td style="border-bottom:1px solid #dde3f2;color:#4a5680;vertical-align:top">${k}</td><td style="border-bottom:1px solid #dde3f2">${esc(v).replace(/\n/g, '<br>')}</td></tr>`).join('')
    + '</table><p style="font:14px Arial,sans-serif;color:#4a5680">The CV is attached. Reply to this email to write to the applicant.</p>';
  const id = crypto.randomUUID(), m = `mix_${id}`, t = `alt_${id}`, file = a.cv.filename;
  const part = (type, body) => `Content-Type: ${type}; charset=utf-8\r\nContent-Transfer-Encoding: base64\r\n\r\n${wrap(b64(body))}\r\n`;
  return [`From: ${head('6th Energy Careers')} <${env.SMTP_USER}>`, `To: <${env.MAIL_TO}>`, `Reply-To: ${head(a.name.replace(/[<>(),;:@\\\[\].]/g, ' '))} <${a.email}>`,
    `Subject: ${head(`Job application: ${a.role}, ${a.name}`)}`, `Date: ${new Date().toUTCString().replace('GMT', '+0000')}`,
    `Message-ID: <${id}@${env.SMTP_USER.split('@')[1]}>`, 'MIME-Version: 1.0', `Content-Type: multipart/mixed; boundary="${m}"`, '',
    `--${m}`, `Content-Type: multipart/alternative; boundary="${t}"`, '',
    `--${t}`, part('text/plain', text) + `--${t}`, part('text/html', html) + `--${t}--`,
    `--${m}`, `Content-Type: ${a.cv.type}`, `Content-Disposition: attachment; filename="${file.replace(/[^\x20-\x7e]/g, '_')}"; filename*=UTF-8''${encodeURIComponent(file)}`,
    'Content-Transfer-Encoding: base64', '', wrap(b64(a.cv.bytes)), `--${m}--`, ''].join('\r\n');
}

export async function smtpSend(env, message) {
  const sock = connect({ hostname: env.SMTP_HOST, port: +env.SMTP_PORT }, { secureTransport: env.SMTP_TLS === 'off' ? 'off' : 'on' });
  const w = sock.writable.getWriter(), r = sock.readable.getReader(), enc = new TextEncoder(), dec = new TextDecoder();
  let buf = '';
  const step = async (cmd, want, label) => {
    if (cmd !== null) await w.write(enc.encode(cmd + '\r\n'));
    for (;;) {
      const end = /^(\d{3})(?: .*)?\r\n/m.exec(buf);
      if (end) { buf = buf.slice(end.index + end[0].length); if (+end[1] !== want) throw new Error(`mail server said ${end[1]} at ${label}`); return; }
      const { value, done } = await r.read();
      if (done) throw new Error(`mail server closed at ${label}`);
      buf += dec.decode(value, { stream: true });
    }
  };
  const work = (async () => {
    await step(null, 220, 'greeting');
    await step(`EHLO ${env.SMTP_USER.split('@')[1]}`, 250, 'hello');
    await step(`AUTH PLAIN ${b64(`\0${env.SMTP_USER}\0${env.SMTP_PASS}`)}`, 235, 'sign-in');
    await step(`MAIL FROM:<${env.SMTP_USER}>`, 250, 'sender');
    await step(`RCPT TO:<${env.MAIL_TO}>`, 250, 'recipient');
    await step('DATA', 354, 'data');
    await step(message.replace(/^\./gm, '..') + '\r\n.', 250, 'message');
  })();
  let timer;
  try {
    await Promise.race([work, new Promise((_, no) => { timer = setTimeout(() => no(new Error('mail server timed out')), 25000); })]);
  } finally { clearTimeout(timer); work.catch(() => {}); sock.close().catch(() => {}); }
}

export default {
  async fetch(req, env) {
    const origin = req.headers.get('Origin') || '';
    const ok = env.ALLOWED_ORIGINS.split(',').map(s => s.trim()).includes(origin);
    const headers = { Vary: 'Origin', 'Cache-Control': 'no-store', ...(ok && { 'Access-Control-Allow-Origin': origin }) };
    const say = (status, error) => Response.json(error ? { ok: false, error } : { ok: true }, { status, headers });

    if (new URL(req.url).pathname !== '/apply') return say(404, 'Not found');
    if (!ok) return say(403, 'Not allowed');
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { ...headers, 'Access-Control-Allow-Methods': 'POST' } });
    if (req.method !== 'POST') return say(405, 'Not allowed');
    if (+req.headers.get('Content-Length') > MAX_CV + 200 * 1024) return say(413, 'Your CV is over 5 MB. Please attach a smaller file.');
    if (env.LIMIT) {
      const { success } = await env.LIMIT.limit({ key: req.headers.get('CF-Connecting-IP') || 'none' });
      if (!success) return say(429, 'Too many tries. Please wait a minute and send again.');
    }
    let form;
    try { form = await req.formData(); } catch { return say(400, 'We could not read the form. Please try again.'); }
    if (form.get('website')) return say(200); // hidden field: only bots fill it
    try {
      await smtpSend(env, buildMail(await readApplication(form), env));
      return say(200);
    } catch (e) {
      if (e instanceof Bad) return say(400, e.message);
      console.error('send failed', e.message); // no applicant details in the logs
      return say(502, 'We could not send your application just now. Please try again in a few minutes.');
    }
  },
};
