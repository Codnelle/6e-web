// 6th Energy job applications, a Vercel function: takes the form, checks it, and emails it with the CV attached.
import { Bad, OPTIONS, buildMail, handle, line } from './_mail.mjs';
export { OPTIONS };

const MAX_CV = 4 * 1024 * 1024; // Vercel takes 4.5 MB for the whole form
const TYPES = {
  pdf: { mime: 'application/pdf', sig: [0x25, 0x50, 0x44, 0x46] },
  docx: { mime: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', sig: [0x50, 0x4b, 0x03, 0x04] },
  doc: { mime: 'application/msword', sig: [0xd0, 0xcf, 0x11, 0xe0] },
};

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

export const POST = req => handle(req, async form => {
  const a = await readApplication(form);
  return buildMail({
    to: 'CAREERS_TO', from: '6th Energy Careers', subject: `Job application: ${a.role}, ${a.name}`, name: a.name, email: a.email, file: a.cv,
    rows: [['Role', a.role], ['Name', a.name], ['Email', a.email], ['Phone', a.phone], ['LinkedIn or GitHub', a.profile || 'Not given'],
      ['Notice period', a.notice], ['Why this role', a.note || 'Not given'], ['CV attached', a.cv.filename]],
    reply: `Your application to 6th Energy: ${a.role}`,
    note: 'Use the link above. The Reply button would write to our own mailbox, not the applicant.',
  });
}, 'We could not send your application just now. Please try again in a few minutes.');
