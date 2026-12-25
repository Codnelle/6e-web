# Careers mailer

Our own replacement for FormSubmit. The application form on the role pages posts here; this checks it and emails it,
CV attached, from our Turbify mailbox. Nothing is stored.

1. In Turbify, create the sending mailbox (`SMTP_USER` in `wrangler.jsonc`) and an app password for it.
2. `npx wrangler deploy` from this folder, signed in to the company Cloudflare account.
3. `npx wrangler secret put SMTP_PASS` and enter the app password. Never put it in a file in this repo.
4. Put the deployed address, ending in `/apply`, in `APPLY_API` in `content/pages.py`, then run `python3 content/build.py`.
5. Send a test application from the live page.

When the site moves to its own domain, add that domain to `ALLOWED_ORIGINS`.
