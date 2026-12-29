"""Private HTML candidate front matter. No ownership, permission or release is implied."""
AUTHOR="Surendra Samant"
CSS="""
.cover{padding:clamp(1.1rem,4vw,3rem);border-top:6px solid #154b83;background:#f2f5f9}
.cover .series{font-weight:700;letter-spacing:.12em;font-size:.8rem;color:#154b83}
.cover h1{font-family:Georgia,serif;font-weight:normal;max-width:23ch;margin:.5em 0;font-size:clamp(1.85rem,5vw,3.6rem);line-height:1.1}
.cover .byline{font-weight:600;font-size:1.25rem;margin:.8rem 0 1.2rem}
.cover .scope{border-top:1px solid #b8c4d3;padding-top:1em;font-size:.95rem}
.cover p{margin:.5em 0}
.author-bio{margin:1.6rem 0;padding:0 0 0 1.2rem;border-left:4px solid #154b83;max-width:74ch}
.author-bio h2{font-size:1.25rem;margin:0 0 .45rem}
.author-bio p{margin:0}
.author-bio + p a{display:inline-block;margin-block:.5em}
"""
def front(body):
    intro,rest=body.split('<p><a href="README.html">',1)
    title=intro.split('</h1>',1)[0]+'</h1>'
    return (f'<header class="cover"><p class="series">BOOK 1 · PRIVATE CANDIDATE 03</p>{title}'
            f'<p class="byline">By {AUTHOR}</p>'
            '<p>21 chapters · 322 sections · 8 companion solutions</p>'
            '<p class="scope">For educational purposes only. '
            'Sections 1.1–1.3 were reconstructed. Their recovery notes remain in the text.</p>'
            '<p>Private review copy. Distribution remains on hold.</p>'
            '</header><section class="author-bio" aria-labelledby="about-author">'
            '<h2 id="about-author">About the Author</h2>'
            f'<p>{AUTHOR} holds a master’s degree in mathematics from Tribhuvan University in Nepal '
            'and a master’s degree in financial mathematics from North Carolina State University in the United States. '
            'He also earned a master’s degree in data science at Ascencia Business School, '
            'part of Collège de Paris in France.</p></section>'
            '<p><a href="README.html">'+rest)
