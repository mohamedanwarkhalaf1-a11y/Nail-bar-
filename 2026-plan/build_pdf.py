#!/usr/bin/env python3
"""Build a single, nicely styled PDF of the Ari Beauty 2026 plan from the
markdown documents in this folder. Run: python3 build_pdf.py"""
import os
import markdown
from weasyprint import HTML

HERE = os.path.dirname(os.path.abspath(__file__))

# Order of documents in the combined PDF
DOCS = [
    ("2026-business-plan.md", "The 2026 Plan"),
    ("reopening-month-plan.md", "Reopening Month — Week by Week"),
    ("hiring-gate-checklist.md", "The Hiring Gate"),
    ("marketing-calendar.md", "Marketing Calendar"),
]

CSS = """
@page {
  size: A4; margin: 22mm 18mm 20mm 18mm;
  @bottom-center {
    content: "Ari Beauty Bahrain · Confidential — prepared for the owner · " counter(page);
    font-size: 8pt; color: #9a8c82; font-family: Georgia, serif;
  }
}
* { box-sizing: border-box; }
body { font-family: Georgia, 'Times New Roman', serif; color: #2c2622;
       font-size: 10.5pt; line-height: 1.5; }
.cover { text-align: center; page-break-after: always; padding-top: 70mm; }
.cover .brand { font-family: 'Helvetica Neue', Arial, sans-serif;
       letter-spacing: 7px; font-size: 26pt; font-weight: 700; color: #b08968; }
.cover .sub { letter-spacing: 4px; font-size: 11pt; color: #8a7a6c;
       margin-top: 4px; font-family: 'Helvetica Neue', Arial, sans-serif; }
.cover .tag { font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 8.5pt;
       letter-spacing: 3px; color: #b08968; margin-top: 30px; }
.cover h1 { font-size: 30pt; margin: 14px 0 6px; color: #2c2622; }
.cover .lede { font-size: 11pt; color: #5a4f47; max-width: 130mm;
       margin: 14px auto 0; }
.cover .foot { position: absolute; bottom: 30mm; left: 0; right: 0;
       font-size: 8.5pt; color: #9a8c82; }
.doc { page-break-before: always; }
h1 { font-size: 19pt; color: #b08968; border-bottom: 2px solid #e8ddd2;
     padding-bottom: 5px; margin: 0 0 10px; }
h2 { font-size: 14pt; color: #6b4f3a; margin: 18px 0 6px;
     border-bottom: 1px solid #efe6db; padding-bottom: 3px; }
h3 { font-size: 11.5pt; color: #8a6d52; margin: 13px 0 4px; }
p { margin: 6px 0; }
table { border-collapse: collapse; width: 100%; margin: 10px 0;
        font-size: 9.3pt; page-break-inside: avoid; }
th { background: #b08968; color: #fff; text-align: left; padding: 6px 8px;
     font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 8.6pt; }
td { padding: 5px 8px; border-bottom: 1px solid #ece3d8; vertical-align: top; }
tr:nth-child(even) td { background: #faf6f1; }
blockquote { background: #f6efe8; border-left: 4px solid #b08968;
     margin: 10px 0; padding: 7px 14px; color: #5a4f47; font-style: italic; }
ul, ol { margin: 6px 0 6px 4px; padding-left: 20px; }
li { margin: 3px 0; }
code { background: #f0e9e1; padding: 1px 4px; border-radius: 3px;
       font-size: 9pt; font-family: 'Courier New', monospace; }
strong { color: #2c2622; }
hr { border: none; border-top: 1px solid #e8ddd2; margin: 14px 0; }
input[type=checkbox] { margin-right: 6px; }
"""

COVER = """
<div class="cover">
  <div class="brand">ARI BEAUTY</div>
  <div class="sub">BAHRAIN</div>
  <div class="tag">CONFIDENTIAL · 2026 PLAN</div>
  <h1>The 2026 Plan</h1>
  <p class="lede">A careful relaunch with one manager and three therapists —
  fill the chairs before hiring, market every month, and rebuild the cash.
  Prepared for the owner of Ari Beauty Bahrain.</p>
  <div class="foot">Based on the 2025 audited statements, payroll grid, and
  per-therapist revenue analysis · CR 164834-1 · June 2026</div>
</div>
"""

md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists"])

parts = [COVER]
for fname, _title in DOCS:
    path = os.path.join(HERE, fname)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    # GitHub-style task list checkboxes -> rendered checkboxes
    text = text.replace("- [ ] ", "- ☐ ").replace("- [x] ", "- ☑ ")
    html_body = md.convert(text)
    md.reset()
    parts.append(f'<div class="doc">{html_body}</div>')

html = f"<html><head><meta charset='utf-8'></head><body>{''.join(parts)}</body></html>"

out = os.path.join(HERE, "Ari_Beauty_2026_Plan.pdf")
HTML(string=html, base_url=HERE).write_pdf(out, stylesheets=[__import__("weasyprint").CSS(string=CSS)])
print("Wrote", out)
