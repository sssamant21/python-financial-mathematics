"""Book 1 public notices and reader reporting links. No reports are submitted by this code."""
from html import escape
from urllib.parse import urlencode,quote

PAGE='copyright-and-corrections.html'
ISSUES='https://github.com/sssamant21/python-financial-mathematics/issues'
TITLE='Copyright Concerns and Corrections'
COPY='© 2026 Surendra Samant'
NOTICE=f'''<section class="author-bio notice" aria-labelledby="copyright">
<h2 id="copyright">Copyright and Disclaimer</h2>
<p><strong>{COPY}.</strong> All rights reserved to the extent permitted by applicable law.</p>
<p>This book is available free of charge for educational and informational purposes. Third-party materials and trademarks belong to their respective owners. No additional license for third-party material is granted here.</p>
<p>The financial models, mathematical examples and Python code are for learning only. They do not constitute financial, investment, legal or other professional advice. Verify calculations, assumptions and code independently before relying on them in practice.</p>
<p><a href="{PAGE}">Report a copyright concern or suggest a correction</a></p></section>'''
CSS="""
.notice p + p{margin-top:.75rem}
.reader-page{max-width:72ch;margin:1.8rem auto 3rem}
.reader-page h1{font-family:Georgia,serif;font-size:clamp(2rem,4vw,2.9rem)}
.reader-page section{border-top:1px solid #cad2df;margin-top:2rem}
.reader-page h2{margin-top:1.25rem}
.public-note{background:#fff6df;border-left:4px solid #b77700;padding:1rem 1.2rem}
.report-link{display:inline-block;font-weight:650;padding:.45rem 0}
footer .reader-links{display:flex;flex-wrap:wrap;gap:.5rem 1.4rem;margin-top:.7rem}
"""
def footer(prefix):
    return (f'<footer>{COPY} · Free educational edition. Review labels describe the manuscript’s editorial history. '
            'Use Tab and the arrow keys to navigate wide examples.'
            f'<div class="reader-links"><a href="{prefix}index.html#copyright">Copyright and Disclaimer</a>'
            f'<a href="{prefix}{PAGE}">{TITLE}</a></div></footer>')

def issue(topic,fields):
    body='Public report for Book 1. Please omit personal information and confidential material.\n\n'+'\n\n'.join(fields)
    return escape(ISSUES+'/new?'+urlencode({'title':'[Book 1] '+topic+' — ','body':body},quote_via=quote))

def page():
    common=['Chapter and section number or title','Book page URL']
    rights=issue('Copyright concern',common+['Material in question and its location','Original work, creator and public source link','Reason for concern and requested action'])
    correction=issue('Correction',common+['What appears incorrect','Suggested correction and supporting reference','For code, include a minimal example with synthetic data, Python version, expected result and actual result'])
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="author" content="Surendra Samant">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{TITLE} · Python Foundations for Financial Mathematics</title>
<link rel="stylesheet" href="book.css"></head><body>
<nav aria-label="Book navigation"><a href="index.html">Book contents</a><a href="index.html#copyright">Copyright and Disclaimer</a></nav>
<main class="reader-page">
<p class="edition">Book 1 · Python Foundations for Financial Mathematics</p>
<h1>{TITLE}</h1>
<p>Help improve the book by flagging missing credit, a possible rights issue, a calculation error or a problem with a Python example.</p>
<p class="public-note"><strong>Reports are public.</strong> The links below open a draft GitHub issue. Sign in to GitHub to submit it. Leave out personal contact details, private documents, credentials and confidential data. Link to the original work instead of pasting copyrighted material.</p>
<section aria-labelledby="rights"><h2 id="rights">Copyright and attribution</h2>
<p>If you believe a passage, exercise, table or code sample needs credit, permission or removal, please include the following.</p>
<ul><li>The chapter, section and page link, with enough detail to locate the material.</li>
<li>The original work’s title, creator and a public source link if available.</li>
<li>Why you’re concerned and what change you’re requesting.</li></ul>
<p>If supporting evidence is confidential, request a private follow-up in the report without including that evidence.</p>
<a class="report-link" href="{rights}">Report a copyright concern on GitHub</a></section>
<section aria-labelledby="corrections"><h2 id="corrections">Corrections and errata</h2>
<p>For a typo, broken link, formula error or unexpected result, include the page link, the section number and your proposed correction. A short calculation or reference helps readers check the result.</p>
<p>For Python examples, include the Python version, a minimal example using synthetic data, and the expected and actual outputs.</p>
<a class="report-link" href="{correction}">Suggest a correction on GitHub</a></section>
<section aria-labelledby="follow"><h2 id="follow">Follow a report</h2>
<p><a href="{ISSUES}?q=is%3Aissue%20%22%5BBook%201%5D%22%20in%3Atitle">Browse open and closed Book 1 reports</a> before filing a new one. If someone has already reported the issue, add any new information to the existing discussion. A report is a request for review and may still be unverified.</p></section>
</main>{footer('')}</body></html>"""
