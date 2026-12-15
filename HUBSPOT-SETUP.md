# Connecting the website forms to HubSpot

All four forms send leads to HubSpot through `leads.js`:
- the homepage demo form
- discovery-call bookings
- resource downloads
- the playbook popup

Until you add your IDs, leads are only kept in the visitor's own browser.

## 1. Create the form in HubSpot

In HubSpot, go to **Marketing → Forms → Create form** and choose an embedded form. Add these fields (all are built-in contact properties):

| Field | HubSpot property |
|---|---|
| First name | `firstname` |
| Last name | `lastname` |
| Email | `email` |
| Company name | `company` |
| Job title | `jobtitle` (filled from "Your role" on the booking page) |
| Message | `message` (gets everything else: request type, resource, booked slot, locations run, focus areas, notes) |

Only Email should be required, because the popup and download forms don't ask for a last name or job title. Then publish the form.

## 2. Copy the two IDs

Open the form, then click **Share** or **Embed**. The embed code contains:
- `portalId: "12345678"`: your account ID
- `formId: "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"`: the form ID

## 3. Paste them into `leads.js`

```js
portalId: '12345678',
formId: 'xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx',
```

That's all. To route demo requests, bookings and downloads into separate HubSpot forms, for example to trigger different workflows or emails, fill in `forms.demo`, `forms.discovery_call` and `forms.lead_magnet` too. Each separate form needs the same fields.

## Optional

- **Visitor tracking.** Set `tracking: true` to load HubSpot's tracking code. Leads then show which pages the person visited before they converted. It sets cookies, so add a cookie notice first.
- **Notifications.** In the form's settings in HubSpot, choose who gets an email for each new submission.
- **Consent.** The forms say "agree to be contacted". If you need GDPR consent records in HubSpot, turn on the form's data-privacy options and link your privacy policy from the forms.

## If something goes wrong

If HubSpot rejects a lead, the visitor sees "Sorry, that didn't send…" with your contact email, and their entry stays on screen so they can try again. The browser console shows HubSpot's reason. The usual cause is a field missing from the HubSpot form: add it, or set `detailsField: ''` in `leads.js` if you don't want the Message field.
