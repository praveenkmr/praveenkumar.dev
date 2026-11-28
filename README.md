# praveenkumar.dev

Single Cloudflare Worker (`portfolio`) serving a hand-written page.

- Edit `index.html` (and `og/card.html` for the link-preview image).
- Re-render preview image (only if card changed):
  `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1200,630 --screenshot="$PWD/og/og.png" "file://$PWD/og/card.html"`
- Build: `python3 build.py` → `dist/worker.js`
- Deploy: `npx wrangler deploy` (needs `npx wrangler login` once)
- Earlier live versions: `backup/` (local only, not in this repo)

## Credits

Layout inspired by [Brittany Chiang](https://brittanychiang.com)'s portfolio. All code was written independently; no code or assets were copied.

## License

The **code** (HTML/CSS/JS, `build.py`, config) is released under the [MIT License](LICENSE).
The **written content and personal information** (bio, experience, publications, name and likeness, link-preview image) are © Praveen Kumar, all rights reserved. Please don't republish them as your own.
