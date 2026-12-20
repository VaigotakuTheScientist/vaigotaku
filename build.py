from pathlib import Path
import subprocess,re
def render(s):
    return subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none'],input=s,text=True).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
p=Path('profile.md').read_text().split('## Projects\n')
a,b=p[1].split('## Timeline\n')
d=re.split(r'^## (?=\d / )',Path('dossier.md').read_text(),flags=re.M)
assert len(d)==10
parts=[('Profile',p[0].split('### The person')[1]),('Projects',a),('Timeline',b),('How to read the dossier',d[0].split('### How to read this')[1])]+[tuple(x.split('\n',1)) for x in d[1:]]
body=''
for i,(title,src) in enumerate(parts):
    key=['profile','projects','timeline','guide'][i] if i<4 else 'chapter-'+str(i-3)
    body+=f'<details id="{key}"><summary>{title}</summary><article>{render(src)}</article></details>\n'
Path('index.html').write_text(Path('template.html').read_text().replace('<!--CONTENT-->',body))
