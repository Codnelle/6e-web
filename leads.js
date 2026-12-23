// Sends every website lead (demo requests, discovery-call bookings, downloads) to HubSpot.
// Set HUBSPOT.portalId and HUBSPOT.formId below; see HUBSPOT-SETUP.md for how to find them.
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
const CONTACT_EMAIL = 'hello@6thenergy.com';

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
      ['Requested slot', lead.slot],
      ['Locations run', lead.size],
      ['What matters most', (lead.focus || []).join(', ')],
      ['Notes', lead.notes],
      ['Source', lead.source]
    ].filter(([, v]) => v).map(([k, v]) => k + ': ' + v).join('\n');
    f.push([HUBSPOT.detailsField, d]);
  }
  return f.filter(([, v]) => v).map(([name, value]) => ({ name, value: String(value) }));
}

// Returns true when the lead reached HubSpot (or HubSpot isn't set up yet), false when sending failed.
window.sendLead = async lead => {
  lead.page = location.pathname; lead.at = new Date().toISOString();
  try { const all = JSON.parse(localStorage.getItem('leads') || '[]'); all.push(lead); localStorage.setItem('leads', JSON.stringify(all)); } catch (e) {}
  const formId = (HUBSPOT.forms && HUBSPOT.forms[lead.type]) || HUBSPOT.formId;
  if (!HUBSPOT.portalId || !formId) { console.warn('HubSpot is not set up in leads.js: lead saved in this browser only.', lead); return true; }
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

// Menu side rail: the group you point at (or tab to) stays open
(function(){document.querySelectorAll('.mr-side').forEach(function(s){var gs=[].slice.call(s.querySelectorAll('.mr-g'));
  function on(g){gs.forEach(function(x){var o=x===g;x.classList.toggle('on',o);var b=x.querySelector('.mr-t');if(b)b.setAttribute('aria-expanded',o)})}
  gs.forEach(function(g){var b=g.querySelector('.mr-t');b.addEventListener('mouseenter',function(){on(g)});b.addEventListener('focus',function(){on(g)});b.addEventListener('click',function(){on(g)})})})})();
