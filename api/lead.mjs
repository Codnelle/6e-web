// 6th Energy website requests, a Vercel function: call bookings, demo requests and downloads, emailed to the team.
import { Bad, OPTIONS, buildMail, handle, line } from './_mail.mjs';
export { OPTIONS };

const TYPES = { discovery_call: 'Call request', demo: 'Demo request', lead_magnet: 'Download' };

export const POST = req => handle(req, async form => {
  const type = TYPES[line(form, 'type', 40)], name = line(form, 'name', 100), email = line(form, 'email', 200), company = line(form, 'company', 150);
  if (!type || !name || !company) throw new Bad('Please fill in every required field.');
  if (!/^[^\s@<>",;]+@[^\s@<>",;]+\.[^\s@<>",;]{2,}$/.test(email)) throw new Bad('Please check your email address.');
  const notes = String(typeof form.get('notes') === 'string' ? form.get('notes') : '').trim().slice(0, 1500);
  const rows = [['Request', type], ['Name', name], ['Company', company], ['Email', email], ['Role', line(form, 'role', 80)],
    ['Locations run', line(form, 'size', 40)], ['What matters most', line(form, 'focus', 200)], ['Resource', line(form, 'resource', 150)],
    ['Notes', notes], ['Sent from page', line(form, 'page', 200)]].filter(([, v]) => v);
  return buildMail({
    to: 'DEMOS_TO', from: 'UNiLENZ website', subject: `${type}: ${company}`, name, email, rows,
    note: type === 'Download' ? 'Reply to this email to write to them.' : 'The visitor was told we will email them to agree a time. Reply to this email to write to them.',
  });
}, 'We could not send your request just now.');
