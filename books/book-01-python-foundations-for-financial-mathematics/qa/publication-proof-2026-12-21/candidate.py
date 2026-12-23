"""Private HTML candidate front matter. No ownership, permission or release is implied."""
AUTHOR="Surendra Samant"
CSS="""
.cover{padding:clamp(1.1rem,4vw,3rem);border-top:6px solid #154b83;background:#f2f5f9}
.cover .series{font-weight:700;letter-spacing:.12em;font-size:.8rem;color:#154b83}
.cover h1{font-family:Georgia,serif;font-weight:normal;max-width:23ch;margin:.5em 0;font-size:clamp(1.85rem,5vw,3.6rem);line-height:1.1}
.cover .byline{font-weight:600;font-size:1.25rem;margin:.8rem 0 1.2rem}
.cover .scope{border-top:1px solid #b8c4d3;padding-top:1em;font-size:.95rem}
.cover p{margin:.5em 0}
.cover + p a{display:inline-block;margin-block:.5em}
"""
def front(body):
    intro,rest=body.split('<p><a href="README.html">',1)
    title=intro.split('</h1>',1)[0]+'</h1>'
    return (f'<header class="cover"><p class="series">BOOK 1 · PRIVATE CANDIDATE 02</p>{title}'
            f'<p class="byline">By {AUTHOR}</p>'
            '<p>21 chapters · 322 sections · 8 companion solutions</p>'
            '<p class="scope">For educational purposes only. '
            'Sections 1.1–1.3 were reconstructed. Their recovery notes remain in the text.</p>'
            '<p>Private review copy. Distribution remains on hold.</p>'
            '</header><p><a href="README.html">'+rest)
