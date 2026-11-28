#!/usr/bin/env python3
"""Build worker.js from index.html (same handler as the original hand-deployed Worker)."""
import json, pathlib
here = pathlib.Path(__file__).parent
html = (here / "index.html").read_text(encoding="utf-8")
import datetime
_now = datetime.date.today()
html = html.replace("{{BUILD_MONTH}}", _now.strftime("%B %Y")).replace("{{BUILD_ISO}}", _now.strftime("%Y-%m"))
import base64
og_png = base64.b64encode((here / "og" / "og.png").read_bytes()).decode()
# Résumé: drop the PDF at resume/resume.pdf and rebuild; the button switches from "coming soon" to a download.
resume = here / "resume" / "resume.pdf"
resume_pdf = base64.b64encode(resume.read_bytes()).decode() if resume.exists() else ""
if resume_pdf:
    import re
    html = re.sub(r"<!--RESUME_BUTTON-->.*?<!--/RESUME_BUTTON-->",
        '<li><a class="btn" href="/resume.pdf" download="Praveen-Kumar-Resume.pdf">'
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>Résumé (PDF)</a></li>',
        html, flags=re.S)
handler = '''
export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (url.hostname.startsWith("www.")) {
      url.hostname = url.hostname.slice(4);
      return Response.redirect(url.toString(), 301);
    }
    if (url.pathname === "/og.png") {
      const bytes = Uint8Array.from(atob(OG_PNG), (c) => c.charCodeAt(0));
      return new Response(bytes, { headers: { "content-type": "image/png", "cache-control": "public, max-age=86400", "x-content-type-options": "nosniff" } });
    }
    if (url.pathname === "/resume.pdf" && RESUME_PDF) {
      const bytes = Uint8Array.from(atob(RESUME_PDF), (c) => c.charCodeAt(0));
      return new Response(bytes, { headers: { "content-type": "application/pdf", "content-disposition": 'inline; filename="Praveen-Kumar-Resume.pdf"', "cache-control": "public, max-age=3600", "x-content-type-options": "nosniff" } });
    }
    if (url.pathname !== "/") return new Response("Not found", { status: 404 });
    return new Response(HTML, {
      headers: {
        "content-type": "text/html; charset=utf-8",
        "cache-control": "public, max-age=300",
        "x-content-type-options": "nosniff",
        "referrer-policy": "strict-origin-when-cross-origin",
        "content-security-policy": "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; frame-ancestors 'none'",
      },
    });
  },
};
'''
(here / "dist").mkdir(exist_ok=True); (here / "dist" / "worker.js").write_text("const HTML = " + json.dumps(html) + ";\nconst OG_PNG = " + json.dumps(og_png) + ";\nconst RESUME_PDF = " + json.dumps(resume_pdf) + ";" + handler, encoding="utf-8")
print("dist/worker.js written,", len(html), "bytes of HTML")
