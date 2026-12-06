import os
import zipfile
import datetime

root = 'dist'
out = 'release/Sparovia-Website-Hosting.zip'

files = []
for base, dirs, names in os.walk(root):
    for n in names:
        p = os.path.join(base, n)
        arc = os.path.relpath(p, root).replace(os.sep, '/')
        files.append((p, arc))
files.sort(key=lambda item: item[1])

with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for p, arc in files:
        z.write(p, arc)

print('entries', len(files))
print('zip bytes', os.path.getsize(out))
print('built', datetime.datetime.now().isoformat(timespec='seconds'))
print('top-level:', sorted({arc.split('/')[0] for _, arc in files}))

with zipfile.ZipFile(out) as z:
    print('integrity (None is good):', z.testzip())
    missing = [a for a in ('index.html', 'product/index.html', 'pricing/index.html',
                           'about/index.html', 'contact/index.html', '404.html',
                           'robots.txt') if a not in z.namelist()]
    print('missing required entries:', missing)
    print('html files:', sum(1 for n in z.namelist() if n.endswith('.html')))
