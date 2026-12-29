// Sends every website lead (demo requests, discovery-call bookings, downloads) by email through api/lead.mjs on Vercel.
// To use HubSpot instead, set HUBSPOT.portalId and HUBSPOT.formId below; see HUBSPOT-SETUP.md for how to find them.
const HUBSPOT = {
  portalId: '',      // your HubSpot account ID, e.g. '12345678'
  formId: '',        // the HubSpot form's ID (a GUID), used for all leads unless overridden below
  forms: {           // optional: a separate HubSpot form per lead type. Leave '' to use formId
    demo: '',
    discovery_call: '',
    lead_magnet: ''
  },
  detailsField: 'message', // HubSpot property that receives the lead's other details as text. '' to skip
  tracking: false          // true loads the HubSpot tracking code (sets cookies: add a cookie notice first)
};
const LEADS_API = 'https://6e-web.vercel.app/api/lead'; // emails the lead to the team (see api/_mail.mjs)
const CONTACT_EMAIL = 'sales@6thenergy.com';

(() => {
  if (HUBSPOT.tracking && HUBSPOT.portalId && !document.getElementById('hs-script-loader')) {
    const s = document.createElement('script');
    s.id = 'hs-script-loader'; s.async = true; s.defer = true;
    s.src = 'https://js.hs-scripts.com/' + HUBSPOT.portalId + '.js';
    document.head.appendChild(s);
  }
})();

const LABELS = { demo: 'Demo request', discovery_call: 'Discovery call', lead_magnet: 'Download' };

function hubspotFields(lead) {
  const name = (lead.name || '').trim().split(/\s+/);
  const f = [
    ['firstname', name[0] || ''],
    ['lastname', name.slice(1).join(' ')],
    ['email', lead.email || ''],
    ['company', lead.company || ''],
    ['jobtitle', lead.role || '']
  ];
  if (HUBSPOT.detailsField) {
    const d = [
      ['Request', LABELS[lead.type] || lead.type],
      ['Resource', lead.resource],
      ['Phone', lead.phone],
      ['Notes', lead.notes],
      ['Source', lead.source]
    ].filter(([, v]) => v).map(([k, v]) => k + ': ' + v).join('\n');
    f.push([HUBSPOT.detailsField, d]);
  }
  return f.filter(([, v]) => v).map(([name, value]) => ({ name, value: String(value) }));
}

// Returns true when the lead was sent, false when it was not.
window.sendLead = async lead => {
  lead.page = location.pathname; lead.at = new Date().toISOString();
  try { const all = JSON.parse(localStorage.getItem('leads') || '[]'); all.push(lead); localStorage.setItem('leads', JSON.stringify(all)); } catch (e) {}
  const formId = (HUBSPOT.forms && HUBSPOT.forms[lead.type]) || HUBSPOT.formId;
  if (!HUBSPOT.portalId || !formId) {
    try {
      const body = new FormData();
      for (const [k, v] of Object.entries(lead)) body.append(k, v);
      const r = await fetch(LEADS_API, { method: 'POST', body });
      return r.ok && (await r.json()).ok === true;
    } catch (e) { console.error('Could not send the request', e); return false; }
  }
  const hutk = (document.cookie.match(/(?:^|;\s*)hubspotutk=([^;]+)/) || [])[1];
  const context = { pageUri: location.href, pageName: document.title };
  if (hutk) context.hutk = hutk;
  try {
    const r = await fetch('https://api.hsforms.com/submissions/v3/integration/submit/' + encodeURIComponent(HUBSPOT.portalId) + '/' + encodeURIComponent(formId), {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ fields: hubspotFields(lead), context })
    });
    if (!r.ok) console.error('HubSpot rejected the lead', r.status, await r.text());
    return r.ok;
  } catch (e) { console.error('Could not reach HubSpot', e); return false; }
};

// Runs send() for a form: disables its button while sending and shows an error if it fails.
window.submitLead = async (form, lead) => {
  const btn = form.querySelector('button[type=submit], button:not([type])');
  let err = form.querySelector('.lead-err');
  if (err) err.remove();
  if (btn) btn.disabled = true;
  const ok = await window.sendLead(lead);
  if (btn) btn.disabled = false;
  if (!ok) {
    err = document.createElement('p');
    err.className = 'lead-err'; err.setAttribute('role', 'alert');
    err.style.cssText = 'color:#ffb040;font-size:.9rem;margin-top:10px';
    err.innerHTML = 'Sorry, that didn\'t send. Please try again, or email us at <a href="mailto:' + CONTACT_EMAIL + '" style="text-decoration:underline">' + CONTACT_EMAIL + '</a>.';
    form.appendChild(err);
  }
  return ok;
};

// The demo form, on every page that has one.
document.addEventListener('submit', async e => {
  const form = e.target;
  if (!form.matches('.dform')) return;
  e.preventDefault();
  if (!await window.submitLead(form, { type: 'demo', ...Object.fromEntries(new FormData(form)) })) return;
  const done = document.createElement('div');
  done.className = 'dform-ok'; done.tabIndex = -1; done.setAttribute('role', 'status');
  done.innerHTML = '<h3>Thank you.</h3><p>We have your request and will email you to agree a time.</p>';
  form.replaceWith(done); done.focus({ preventScroll: true });
});
