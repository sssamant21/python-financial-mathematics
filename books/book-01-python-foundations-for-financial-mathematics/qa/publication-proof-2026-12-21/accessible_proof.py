"""Apply once to the trusted Pandoc proof shell. Leave code and MathML intact."""
import re

CSS = """
:focus-visible{outline:3px solid #804600;outline-offset:2px}
pre:focus-visible,.table-wrap:focus-visible,.math-wrap:focus-visible{outline-offset:0}
.table-wrap table{overflow-wrap:normal}
.math-wrap{display:inline-block;vertical-align:middle;overflow-x:auto;max-width:100%}
.math-wrap.block{display:block;margin:.75em auto}
.math-wrap math{width:max-content;max-width:none;margin-inline:auto}
@media print{.math-wrap{overflow:visible}}
"""

def enhance(page):
    counter = iter(range(1,1+page.count('<pre')))
    def listing(match):
        return f'<pre tabindex="0" role="group" aria-label="Code or output {next(counter)}"{match[1]}>'
    page = re.sub(r'<pre([^>]*)>',listing,page)
    tables = iter(range(1,1+page.count('aria-label="Scrollable table"')))
    page = re.sub('aria-label="Scrollable table"',lambda m:f'aria-label="Table {next(tables)}"',page)
    formulas = iter(range(1,1+page.count('<math ')))
    def formula(match):
        return (f'<span class="math-wrap {match[1]}" tabindex="0" role="group" '
                f'aria-label="Formula {next(formulas)}">{match[0]}</span>')
    return re.sub(r'<math display="(block|inline)"[^>]*>.*?</math>',formula,page,flags=re.S)
