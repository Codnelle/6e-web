// 6th Energy careers mailer, a Vercel function. Takes the application form, checks it, and emails it with the CV attached
// from our own company mailbox (Turbify). Nothing is stored here.
// The mailbox password is the Vercel environment variable SMTP_PASS and never goes in this repo.
import tls from 'node:tls';
import net from 'node:net';

const env = {
  MAIL_TO: 'kashish.sharma@6thenergy.com',
  SMTP_USER: 'kashish.sharma@6thenergy.com', // the mailbox that sends; SMTP_PASS is its app password
  SMTP_HOST: 'smtp.bizmail.yahoo.com',
  SMTP_PORT: '465',
  ALLOWED_ORIGINS: 'https://codnelle.github.io', // comma separated; the site's own Vercel address is always allowed
  ...process.env,
};
const MAX_CV = 4 * 1024 * 1024; // Vercel takes 4.5 MB for the whole form
const TYPES = {
  pdf: { mime: 'application/pdf', sig: [0x25, 0x50, 0x44, 0x46] },
  docx: { mime: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', sig: [0x50, 0x4b, 0x03, 0x04] },
  doc: { mime: 'application/msword', sig: [0xd0, 0xcf, 0x11, 0xe0] },
};
const esc = s => s.replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const line = (f, k, max) => String(typeof f.get(k) === 'string' ? f.get(k) : '').replace(/[\x00-\x1f\x7f]+/g, ' ').trim().slice(0, max);

class Bad extends Error {}

async function readApplication(form) {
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
  if (cv.size > MAX_CV) throw new Bad('Your CV is over 4 MB. Please attach a smaller file.');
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

function buildMail(a) {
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

async function smtpSend(message) {
  const at = { host: env.SMTP_HOST, port: +env.SMTP_PORT };
  const sock = env.SMTP_TLS === 'off' ? net.connect(at) : tls.connect({ ...at, servername: at.host });
  sock.setEncoding('utf8');
  let buf = '', wake = () => {}, dead = null;
  sock.on('data', d => { buf += d; wake(); });
  sock.on('error', e => { dead = dead || e.code || e.message; wake(); });
  sock.on('close', () => { dead = dead || 'closed'; wake(); });
  sock.setTimeout(20000, () => { dead = 'timed out'; sock.destroy(); });
  const step = async (cmd, want, label) => {
    if (cmd !== null) sock.write(cmd + '\r\n');
    for (;;) {
      const end = /^(\d{3})(?: .*)?\r\n/m.exec(buf);
      if (end) { buf = buf.slice(end.index + end[0].length); if (+end[1] !== want) throw new Error(`mail server said ${end[1]} at ${label}`); return; }
      if (dead) throw new Error(`mail server ${dead} at ${label}`);
      await new Promise(r => { wake = r; });
    }
  };
  try {
    await step(null, 220, 'greeting');
    await step(`EHLO ${env.SMTP_USER.split('@')[1]}`, 250, 'hello');
    await step(`AUTH PLAIN ${b64(`\0${env.SMTP_USER}\0${env.SMTP_PASS}`)}`, 235, 'sign-in');
    await step(`MAIL FROM:<${env.SMTP_USER}>`, 250, 'sender');
    await step(`RCPT TO:<${env.MAIL_TO}>`, 250, 'recipient');
    await step('DATA', 354, 'data');
    await step(message.replace(/^\./gm, '..') + '\r\n.', 250, 'message');
    sock.end('QUIT\r\n');
  } catch (e) { sock.destroy(); throw e; }
}

// at most 5 tries a minute from one address (per running copy of this function)
const tries = new Map();
function tooMany(ip) {
  const now = Date.now();
  if (tries.size > 5000) tries.clear();
  const t = (tries.get(ip) || []).filter(x => now - x < 60000);
  t.push(now); tries.set(ip, t);
  return t.length > 5;
}

function access(req) {
  const origin = req.headers.get('origin') || '';
  let own = false;
  try { own = new URL(origin).host === req.headers.get('host'); } catch {}
  const ok = own || env.ALLOWED_ORIGINS.split(',').map(s => s.trim()).includes(origin);
  return { ok, headers: { Vary: 'Origin', 'Cache-Control': 'no-store', ...(ok && { 'Access-Control-Allow-Origin': origin }) } };
}

export function OPTIONS(req) {
  const { ok, headers } = access(req);
  return new Response(null, { status: ok ? 204 : 403, headers: { ...headers, 'Access-Control-Allow-Methods': 'POST' } });
}

export async function POST(req) {
  const { ok, headers } = access(req);
  const say = (status, error) => Response.json(error ? { ok: false, error } : { ok: true }, { status, headers });
  if (!ok) return say(403, 'Not allowed');
  if (tooMany(req.headers.get('x-real-ip') || 'none')) return say(429, 'Too many tries. Please wait a minute and send again.');
  let form;
  try { form = await req.formData(); } catch { return say(400, 'We could not read the form. Please try again.'); }
  if (form.get('website')) return say(200); // hidden field: only bots fill it
  try {
    const mail = buildMail(await readApplication(form));
    if (!env.SMTP_PASS) throw new Error('SMTP_PASS is not set');
    await smtpSend(mail);
    return say(200);
  } catch (e) {
    if (e instanceof Bad) return say(400, e.message);
    console.error('send failed:', e.message); // no applicant details in the logs
    return say(502, 'We could not send your application just now. Please try again in a few minutes.');
  }
}
