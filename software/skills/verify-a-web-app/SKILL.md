---
name: verify-a-web-app
description: Check a web app in headless Chromium with Playwright, the way a user would, before opening a pull request. Use for any change with a browser user interface.
---
# Verify a web app

Unit tests do not show that a page works. Before opening a pull request for a
change with a user interface, load it in a real browser.

1. Build it and start it the way the README says (for example `npm run build`
   and `npm run preview`, or `npm run dev`), in the background.
2. Install Playwright's Chromium if it is missing:
   `npx playwright install --with-deps chromium`.
3. With a short Playwright script, open the page and check:
   - it loads, with no errors in the console and no failed requests;
   - the changed part of the page is there and responds to input;
   - a screenshot of it, saved under `/tmp`, looks right when you read it.
   - when speed matters, the full-size case (see `prove-it-works`): set the plan's
     `viewport` and `deviceScaleFactor`, fill the page with the largest case, and
     count `requestAnimationFrame` calls over three seconds, empty and full.
4. For apps that use the camera or microphone, launch Chromium with
   `--use-fake-ui-for-media-stream` and `--use-fake-device-for-media-stream`
   for a fake camera and microphone.
5. Stop the server when done.

Say in the pull request what you checked, and what a headless browser cannot
show (real camera input, audio output, gestures, performance on a real device),
so the person knows what to try themselves.

Runs have open internet access, so a page can load CDNs and model files at run
time. If a host is unreachable, report it rather than working around it.
