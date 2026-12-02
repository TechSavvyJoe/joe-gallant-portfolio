# Cloudflare hosting

The portfolio is served by the `joe-gallant-portfolio` Worker in account `c7d37a87f560c6eac566c62db586288d`.

- Primary address: https://joegallant.me
- www redirects to the primary address, retaining the path and query.
- The previous customer hub remains on https://hub.joegallant.me using the existing `joe-hub` Worker.
- GoDaddy remains the registrar. Cloudflare manages the existing zone and Worker custom domains.

## Publish updates

Run `python3 tools/prepare_deploy.py`, then `wrangler deploy --config wrangler.jsonc` with an authenticated Cloudflare account. The packaging helper includes only public website files, the current résumé, and browser assets. It excludes source tools, CSV exports, Git data, and original documents.

Verify the homepage, career controls, résumé page, PDF/Word downloads, www redirect, and the separate hub after publishing. Cloudflare configuration is in `wrangler.jsonc`; generated assets and Wrangler state are ignored by Git.

## Previous hub and rollback

The hub's local configuration at `/Users/joegallant/Code/apps/joe-hub/wrangler.jsonc` now lists only `hub.joegallant.me`, with its future `SITE_URL` set to that address. Its application code, data, secrets, and running deployment were not changed during this cutover. Existing integrations that explicitly use the old apex origin must use the hub hostname when maintained; the portfolio does not provide the hub API or backend.

To undo the domain cutover, use Cloudflare's Worker custom-domain settings to attach `joegallant.me` and `www.joegallant.me` to `joe-hub` again, leaving its hub hostname attached. The original hub Worker and its bindings remain available. Update both repositories' domain configurations to match before subsequent deploys.
