"""Regenerate the offline viewer with Python Markdown."""
from pathlib import Path
import json
import markdown
import verify

root=Path(__file__).resolve().parent
def read(name):
    return (root/name).read_text(encoding='utf-8')

if __name__=='__main__':
    data=verify.run()
    notes=markdown.markdown(read("The-Infinite-Point.md"),extensions=['tables','sane_lists','fenced_code'])
    html=read("template.html").replace('__PROOF__',notes)
    html=html.replace('__DATA__',json.dumps(data,separators=(',',':')))
    html=html.replace('__SCRIPT__',read('render.js')+'\n'+read('explore.js'))
    (root/'Parallax-III.html').write_text(html,encoding='utf-8')
    print("Built Parallax-III.html")
