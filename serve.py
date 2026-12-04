import os, re, shutil, zipfile, subprocess
from http.server import HTTPServer, BaseHTTPRequestHandler

SAFE = re.compile(r'^[\w.\-]+$')  # ASCII-only file names

def ascii_copy(name):
    base, ext = os.path.splitext(name)
    if not SAFE.fullmatch(name):
        name = 'hockey_presentation' + ext.lower()
    return name

FILES = []
# main pptx
src = 'Плюсы_и_минусы_хоккея.pptx'
shutil.copy(src, 'static/' + ascii_copy(src))
FILES.append(ascii_copy(src))
for f in sorted(os.listdir('hockey_assets')):
    shutil.copy('hockey_assets/' + f, 'static/' + f)
    FILES.append(f)

with zipfile.ZipFile('static/hockey_project.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in FILES:
        z.write('static/' + f, f)
for py in ['make_images.py', 'make_pptx.py']:
    with open(py, 'rb') as fin, open('static/' + py, 'wb') as fout:
        shutil.copyfileobj(fin, fout)

INDEX = '''<html><head><meta charset="utf-8"><title>Скачать презентацию</title>
<style>body{font-family:sans-serif;max-width:700px;margin:40px auto;padding:0 20px}
a{display:block;padding:12px 16px;margin:10px 0;background:#0b5ed7;color:#fff;
text-decoration:none;border-radius:8px;font-size:18px}
a:hover{background:#0a53be} .big{background:#198754;font-size:22px}</style></head><body>
<h2>🏒 Хоккей: плюсы и минусы — файлы для скачивания</h2>
<a class="big" href="/hockey_presentation.pptx">⬇ Плюсы_и_минусы_хоккея.pptx (презентация, ~400 КБ)</a>
<a href="/hockey_project.zip">⬇ hockey_project.zip (всё сразу: презентация + картинки + скрипты)</a>
<hr><h3>Картинки и графики по отдельности:</h3>'''
for f in FILES:
    if f.endswith('.pptx'): continue
    INDEX += f'<a style="background:#495057;font-size:14px" href="/{f}">{f}</a>'
INDEX += '</body></html>'
open('static/index.html', 'w').write(INDEX)

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        name = self.path.lstrip('/') or 'index.html'
        path = os.path.join('static', os.path.basename(name))
        if not os.path.isfile(path):
            self.send_error(404); return
        ctype = {'.pptx': 'application/vnd.openxmlformats-officedocument.presentationml.presentation',
                 '.zip': 'application/zip', '.png': 'image/png', '.py': 'text/plain',
                 '.html': 'text/html; charset=utf-8'}.get(os.path.splitext(path)[1], 'application/octet-stream')
        data = open(path, 'rb').read()
        self.send_response(200)
        self.send_header('Content-Type', ctype)
        if path.endswith('.pptx'):
            self.send_header('Content-Disposition', "attachment; filename*=UTF-8''%D0%9F%D0%BB%D1%8E%D1%81%D1%8B_%D0%B8_%D0%BC%D0%B8%D0%BD%D1%83%D1%81%D1%8B_%D1%85%D0%BE%D0%BA%D0%BA%D0%B5%D1%8F.pptx")
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def log_message(self, *a): pass

subprocess.Popen(['python3', '-m', 'http.server', '8000', '--bind', '127.0.0.1', '--directory', 'static'])
from pyngrok import ngrok
url = ngrok.connect(8000, 'http').public_url
print('PUBLIC URL:', url)
open('share_url.txt', 'w').write(url + '\n')
