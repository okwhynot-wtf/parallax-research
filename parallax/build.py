"""Rebuild the offline viewer (needs python -m pip install Markdown)."""
from pathlib import Path
import markdown
import verify

root = Path(__file__).resolve().parent
verify.main()
def read(name):
    return (root/name).read_text(encoding='utf-8')
html = read('template.html').replace('__DATA__',read('certificate.json')).replace('__SCRIPT__',read('viewer.js'))
notes = markdown.markdown(read('Proof.md'), extensions=['tables','fenced_code','sane_lists'])
(root/'Parallax.html').write_text(html.replace('__PROOF__',notes),encoding='utf-8')
