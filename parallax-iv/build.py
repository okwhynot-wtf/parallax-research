"""Build the self-contained viewer with Python Markdown."""
from pathlib import Path
import json
import markdown
from verify import run

root=Path(__file__).resolve().parent
def read(name):
    return (root/name).read_text(encoding='utf-8')

if __name__=='__main__':
    data=run()
    notes=markdown.markdown(read('Every-Point.md'),extensions=['tables','sane_lists','fenced_code'])
    template=read('template.html').replace('__PROOF__',notes)
    script='\n'.join(read(p) for p in ('decode.js','render.js','explore.js'))
    contents=template.replace('__DATA__',json.dumps(data,separators=(',',':'))).replace('__SCRIPT__',script)
    (root/'Parallax-IV.html').write_text(contents,encoding='utf-8')
    print("Built Parallax-IV.html")
