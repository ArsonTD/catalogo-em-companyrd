import re, base64
src = open('build/catalogo.src.html', encoding='utf-8').read()
uri = lambda f: "data:image/jpeg;base64," + base64.b64encode(open(f, 'rb').read()).decode()
out, n = re.subn(r"'(img/[\w-]+\.jpg)'", lambda m: "'" + uri(m.group(1)) + "'", src)
out = out.replace('LOGO_SRC', uri('img/logo.jpg'))
for f in ('catalogo-em-companyrd.html', 'index.html'): open(f, 'w', encoding='utf-8').write(out)
print(n, 'imagenes', len(out)//1024, 'KB')
