"""Guarda los titulares en publico/noticias.json. Lo ejecuta GitHub cada hora."""
import json
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

RSS = "https://feeds.bbci.co.uk/mundo/rss.xml"

pedido = urllib.request.Request(RSS, headers={"User-Agent": "panel-tv/1.0"})
with urllib.request.urlopen(pedido, timeout=20) as respuesta:
    raiz = ET.fromstring(respuesta.read())

titulares = [(i.findtext("title") or "").strip() for i in raiz.iter("item")]
titulares = [t for t in titulares if t][:12]
if not titulares:
    # Al fallar aqui no se publica nada y queda en linea la version anterior.
    raise SystemExit("La fuente no trajo titulares")

destino = Path(__file__).resolve().parent / "publico" / "noticias.json"
destino.write_text(json.dumps({"fuente": "BBC Mundo", "titulares": titulares}, ensure_ascii=False), encoding="utf-8")
print(f"{len(titulares)} titulares guardados")
