# STATGOAT

Índice compuesto de valor histórico de jugadores de BAA, NBA y ABA. 2.908 jugadores, 1947–2026.

La web es un único fichero HTML estático. Toda la interactividad (sliders de pesos, buscador, fichas) se calcula en el navegador; no hay servidor ni base de datos.

---

## Qué hace cada cosa

```
scripts/
  fetch_sources.py       descarga las fuentes externas y verifica que llegan enteras
  statgoat_pipeline.py   z-scores por temporada y agregación de carrera
  statgoat_compose.py    playoffs, premios, anillos, bonus y puntuación final
  export_web.py          exporta los 2.908 jugadores a JSON columnar
  build_site.py          ensambla public/index.html
  verify_build.py        12 comprobaciones; si alguna falla, no se publica

web/
  head.html              estructura y estilos (contiene el marcador const RAW=__DATA__;)
  app.js                 lógica del visor

data/
  champions.csv          campeones por temporada — MANTENIMIENTO MANUAL, 1 fila al año
  playoff_ppg_career.csv anotación de playoffs de carrera — MANTENIMIENTO MANUAL
  raw/                   descargado automáticamente, no se versiona
  build_info.json        qué versión de cada fuente se usó en el último build

public/
  index.html             la web (se regenera sola)
  data.json              los datos crudos, por si alguien quiere reutilizarlos
```

## Actualización automática

`.github/workflows/rebuild.yml` se ejecuta:

- **cada lunes a las 04:00 UTC**
- cuando tocas algo en `scripts/`, `web/` o los CSV estáticos
- a mano, desde la pestaña Actions → Rebuild STATGOAT → Run workflow

El ciclo es: descarga fuentes → recalcula todo → verifica → si algo cambió, hace commit de `public/` y Vercel republica solo.

Si una fuente falla o la verificación no pasa, **el Action aborta y la web se queda con la versión anterior**. Nunca se publica un índice roto.

### Cadencia real de los datos

El volcado de Basketball-Reference se refresca cada cierto tiempo, no en directo. El ciclo efectivo es: cuando la fuente publica datos nuevos, esta web los recoge en el siguiente lunes (o antes, si lanzas el workflow a mano).

Un índice de carrera no se mueve en tiempo real. Un partido suelto cambia la media de una carrera de quince años en milésimas.

## Mantenimiento manual: dos veces al año

Hay dos ficheros que ninguna fuente abierta sirve en bruto y que hay que tocar a mano al acabar cada temporada:

**1. `data/champions.csv`** — añade una fila:
```csv
2027,NBA,XXX
```
donde `XXX` es la abreviatura del equipo campeón tal como aparece en `data/raw/bref/Team Abbrev.csv` para esa temporada.

**2. `data/playoff_ppg_career.csv`** — anotación de playoffs de carrera, del leaderboard de Basketball-Reference. Solo cubre el top 250; el resto se estima con la anotación de liga regular.

**3. `scripts/statgoat_compose.py`** — el diccionario `FMVP` necesita una línea nueva por año:
```python
2027: 'Nombre del Finals MVP',
```

El parche manual del MVP 2026 se desactiva solo en cuanto la fuente incluya esa votación. No hay que tocarlo.

## Ejecutar en local

```bash
pip install -r requirements.txt
python scripts/fetch_sources.py
python scripts/statgoat_pipeline.py
python scripts/statgoat_compose.py
python scripts/export_web.py
python scripts/build_site.py
python scripts/verify_build.py
open public/index.html
```

Tarda unos 3 minutos en total, casi todo en la descarga.

## Metodología

Ninguna estadística se compara en bruto entre épocas. Todo se convierte a z-score dentro de su propia temporada y liga, contra los jugadores cualificados de ese año. Se mide dominancia relativa, no producción absoluta.

Siete bloques ponderables: Producción (15%), Eficiencia (7%), Impacto (20%), Defensa (13%), Playoffs (20%), Títulos (15%), Premios (10%). Los pesos se cambian en vivo desde la web.

El glosario completo está en la propia página.

## Fuentes

- Basketball-Reference, vía el volcado público de `sumitrodatta/bball-reference-datasets`
- RAPTOR de FiveThirtyEight, CC BY 4.0
- NBA.com para campeones y Finals MVP

Si reutilizas esto, cita las tres.

## Aviso

STATGOAT no está afiliado a la NBA, la NBPA, Basketball-Reference ni FiveThirtyEight. Es un análisis histórico bajo una ponderación concreta: no es predicción, ni recomendación de apuestas, ni una verdad establecida.
