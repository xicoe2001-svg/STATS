#!/usr/bin/env python3
"""Ensambla public/index.html a partir de web/head.html, web/app.js y los datos."""
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
head = (ROOT / 'web' / 'head.html').read_text(encoding='utf-8')
app = (ROOT / 'web' / 'app.js').read_text(encoding='utf-8')
data = (ROOT / 'build' / 'all.min.json').read_text(encoding='utf-8')
info = json.loads((ROOT / 'data' / 'build_info.json').read_text(encoding='utf-8'))

if 'const RAW=__DATA__;' not in head:
    raise SystemExit('ABORTA: la plantilla no contiene el marcador const RAW=__DATA__;')

meta = {
    'built': datetime.now(timezone.utc).strftime('%d/%m/%Y'),
    'season_max': info.get('season_max'),
    'season_min': info.get('season_min'),
}
html = head.replace('const RAW=__DATA__;',
                    f'const BUILD={json.dumps(meta, ensure_ascii=False)};\n'
                    f'const RAW={data};\n{app}')

out = ROOT / 'public'
out.mkdir(exist_ok=True)
(out / 'index.html').write_text(html, encoding='utf-8')

# ficheros auxiliares de un sitio publicado
(out / 'robots.txt').write_text('User-agent: *\nAllow: /\n', encoding='utf-8')
(out / 'data.json').write_text(data, encoding='utf-8')   # datos crudos, reutilizables

print(f'public/index.html · {len(html)//1024} KB · temporadas hasta {meta["season_max"]}')
