// Shared by apply.mjs (job applications) and lead.mjs (bookings and downloads): checks the sender, builds the email, and
// sends it from our own company mailbox (Turbify). Nothing is stored here. The underscore keeps this file from being a page.
// Who receives what: CAREERS_TO and DEMOS_TO, comma separated. Change them in Vercel (Settings, Environment Variables), then
// redeploy; only the sending mailbox needs a password. Keep other people's addresses out of this repo, it is public.
// The mailbox password is the Vercel environment variable SMTP_PASS and never goes in this repo.
import tls from 'node:tls';
import net from 'node:net';

export const env = {
  CAREERS_TO: 'kashish.sharma@6thenergy.com', // job applications
  DEMOS_TO: 'kashish.sharma@6thenergy.com', // demo requests
  SMTP_USER: 'kashish.sharma@6thenergy.com', // the mailbox that sends; SMTP_PASS is its app password
  SMTP_HOST: 'smtp.bizmail.yahoo.com',
  SMTP_PORT: '465',
  ALLOWED_ORIGINS: 'https://codnelle.github.io', // comma separated; the site's own Vercel address is always allowed
  ...process.env,
};
export const esc = s => s.replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
export const line = (f, k, max) => String(typeof f.get(k) === 'string' ? f.get(k) : '').replace(/[\x00-\x1f\x7f]+/g, ' ').trim().slice(0, max);

export class Bad extends Error {}

function people(key) {
  const all = env[key].split(/[,;\s]+/).filter(Boolean), ok = all.filter(a => /^[^\s@<>",;]+@[^\s@<>",;]+\.[^\s@<>",;]{2,}$/.test(a));
  if (ok.length < all.length) console.error(`${key}: skipped ${all.length - ok.length} address(es) that are not valid`);
  if (!ok.length) throw new Error(`${key} has no valid address`);
  return [...new Set(ok)];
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

// to: the setting that lists who receives it. rows: [label, value] pairs. file: optional { filename, type, bytes }. note: the line under the table.
// The mail goes out without a Reply-To: Turbify refuses (550) any message whose Reply-To is outside our own domain, so the
// email carries a link that writes to the person instead.
export function buildMail({ to, from, subject, name, email, rows, note, reply, file }) {
  const list = people(to);
  const text = rows.map(([k, v]) => `${k}: ${v}`).join('\n') + `\n\nWrite to ${name}: ${email}\n${note}`;
  const html = '<table cellpadding="8" style="border-collapse:collapse;font:15px/1.5 Arial,sans-serif;color:#08143f">'
    + rows.map(([k, v]) => `<tr><td style="border-bottom:1px solid #dde3f2;color:#4a5680;vertical-align:top">${k}</td><td style="border-bottom:1px solid #dde3f2">${esc(v).replace(/\n/g, '<br>')}</td></tr>`).join('')
    + `</table><p style="font:16px Arial,sans-serif;margin:22px 8px 10px"><a href="mailto:${esc(encodeURIComponent(email).replace('%40', '@'))}?subject=${encodeURIComponent(reply)}" style="color:#1d6f2c;font-weight:bold">Write to ${esc(name)}</a></p>`
    + `<p style="font:14px Arial,sans-serif;color:#4a5680;margin:0 8px">${note}</p>`;
  const id = crypto.randomUUID(), m = `mix_${id}`, t = `alt_${id}`;
  const part = (type, body) => `Content-Type: ${type}; charset=utf-8\r\nContent-Transfer-Encoding: base64\r\n\r\n${wrap(b64(body))}\r\n`;
  const attached = file ? [`--${m}`, `Content-Type: ${file.type}`,
    `Content-Disposition: attachment; filename="${file.filename.replace(/[^\x20-\x7e]/g, '_')}"; filename*=UTF-8''${encodeURIComponent(file.filename)}`,
    'Content-Transfer-Encoding: base64', '', wrap(b64(file.bytes))] : [];
  const message = [`From: ${head(from)} <${env.SMTP_USER}>`, `To: ${list.map(a => `<${a}>`).join(',\r\n ')}`,
    `Subject: ${head(subject)}`, `Date: ${new Date().toUTCString().replace('GMT', '+0000')}`,
    `Message-ID: <${id}@${env.SMTP_USER.split('@')[1]}>`, 'MIME-Version: 1.0', `Content-Type: multipart/mixed; boundary="${m}"`, '',
    `--${m}`, `Content-Type: multipart/alternative; boundary="${t}"`, '',
    `--${t}`, part('text/plain', text) + `--${t}`, part('text/html', html) + `--${t}--`, ...attached, `--${m}--`, ''].join('\r\n');
  return { list, message };
}

async function smtpSend({ list, message }) {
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
      const end = /^(\d{3})(?: (.*))?\r\n/m.exec(buf);
      if (end) { buf = buf.slice(end.index + end[0].length); if (+end[1] !== want) throw Object.assign(new Error(`mail server said ${end[1]} at ${label}`), { code: +end[1], said: (end[2] || '').replace(/\S+@\S+/g, '(address)').slice(0, 200) }); return; }
      if (dead) throw new Error(`mail server ${dead} at ${label}`);
      await new Promise(r => { wake = r; });
    }
  };
  try {
    await step(null, 220, 'greeting');
    await step(`EHLO ${env.SMTP_USER.split('@')[1]}`, 250, 'hello');
    await step(`AUTH PLAIN ${b64(`\0${env.SMTP_USER}\0${env.SMTP_PASS}`)}`, 235, 'sign-in');
    await step(`MAIL FROM:<${env.SMTP_USER}>`, 250, 'sender');
    let refused = null, accepted = 0; // one wrong address must not stop the others
    for (const [i, a] of list.entries()) {
      try { await step(`RCPT TO:<${a}>`, 250, `recipient ${i + 1}`); accepted++; }
      catch (e) { if (!e.code) throw e; refused = e; console.error(e.message); }
    }
    if (!accepted) throw refused;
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

// Runs one form: sender check, rate limit, hidden bot field, then make(form) builds the email and it is sent.
export async function handle(req, make, failed) {
  const { ok, headers } = access(req);
  const say = (status, error) => Response.json(error ? { ok: false, error } : { ok: true }, { status, headers });
  if (!ok) return say(403, 'Not allowed');
  if (tooMany(req.headers.get('x-real-ip') || 'none')) return say(429, 'Too many tries. Please wait a minute and send again.');
  let form;
  try { form = await req.formData(); } catch { return say(400, 'We could not read the form. Please try again.'); }
  if (form.get('website')) return say(200); // hidden field: only bots fill it
  try {
    const mail = await make(form);
    if (!env.SMTP_PASS) throw new Error('SMTP_PASS is not set');
    await smtpSend(mail);
    return say(200);
  } catch (e) {
    if (e instanceof Bad) return say(400, e.message);
    console.error('send failed:', e.message, e.said || ''); // no applicant details in the logs
    // a short code for whoever is fixing it: no-password, 535-sign-in, or the connection error
    const why = !env.SMTP_PASS ? 'no-password' : e.message.replace(/^mail server (said )?/, '').replace(/ at /, '-').replace(/[^\w-]+/g, '-').slice(0, 60);
    return Response.json({ ok: false, error: failed, why, said: e.said }, { status: 502, headers });
  }
}
