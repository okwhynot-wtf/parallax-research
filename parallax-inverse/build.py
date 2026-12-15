"""Build the offline research explorer. Needs Python Markdown."""
import json
from pathlib import Path
import markdown
import check

base=Path(__file__).resolve().parent
def read(p):
    return (base/p).read_text(encoding='utf8')

def build():
    data=check.run()
    masks=json.dumps(data['masks'],separators=(',',':'))
    proof=markdown.markdown(read('The-Diagonal.md'),extensions=['tables','sane_lists','fenced_code'])
    scripts=read('projection.js')+'\n'+read('explore.js')
    result=read('template.html').replace('__PROOF__',proof).replace('__MASKS__',masks).replace('__SCRIPT__',scripts)
    (base/'Parallax-II.html').write_text(result,encoding='utf8')
    print('Built Parallax-II.html')

if __name__=='__main__':
    build()
