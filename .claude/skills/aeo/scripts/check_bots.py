#!/usr/bin/env python3
"""Comprueba si los rastreadores de IA pueden leer una web.

Pide cada URL con el nombre de agente (User-Agent) de cada bot y lo compara
con la respuesta que recibe un navegador normal. Tambien lee el robots.txt y
mide cuanto texto hay en el HTML sin ejecutar JavaScript.

Uso:
  python3 check_bots.py https://ejemplo.com/ https://ejemplo.com/precios \
      --expect "49 €" --expect "usuarios ilimitados" --json acceso.json

Limite: la prueba se hace desde este equipo cambiando solo el User-Agent. Un
cortafuegos que verifica la IP real de cada bot puede bloquear esta prueba y
dejar pasar al bot de verdad, o al reves. Un bloqueo que salga aqui se confirma
en los logs del servidor o en el panel del CDN antes de darlo por cierto.
"""
import argparse
import gzip
import json
import re
import sys
import time
import urllib.error
import urllib.request
import urllib.robotparser
import zlib
from html.parser import HTMLParser
from urllib.parse import urlparse

NAVEGADOR = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

# Usos:
#   entrenamiento  -> recoge paginas para entrenar modelos; bloquearlo no saca
#                     a la marca de las respuestas con busqueda.
#   indice         -> construye el indice del que salen las respuestas con busqueda.
#   visita         -> entra en el momento en que una persona pregunta; si se
#                     bloquea, el motor no puede leer la pagina que iba a citar.
#   buscador       -> buscador clasico del que tambien beben los motores de IA.
# Los User-Agent son los publicados por cada operador; la version cambia con
# el tiempo, pero los servidores filtran por el nombre, que es lo que importa.
# Con ua = None el bot solo existe como regla de robots.txt y no se hace peticion.
BOTS = [
    ("OAI-SearchBot", "OpenAI", "indice",
     "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot)"),
    ("ChatGPT-User", "OpenAI", "visita",
     "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ChatGPT-User/1.0; +https://openai.com/bot)"),
    ("GPTBot", "OpenAI", "entrenamiento",
     "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.2; +https://openai.com/gptbot)"),
    ("Claude-SearchBot", "Anthropic", "indice",
     "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Claude-SearchBot/1.0; +https://www.anthropic.com)"),
    ("Claude-User", "Anthropic", "visita",
     "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Claude-User/1.0; +Claude-User@anthropic.com)"),
    ("ClaudeBot", "Anthropic", "entrenamiento",
     "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ClaudeBot/1.0; +claudebot@anthropic.com)"),
    ("PerplexityBot", "Perplexity", "indice",
     "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)"),
    ("Perplexity-User", "Perplexity", "visita",
     "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Perplexity-User/1.0; +https://perplexity.ai/perplexity-user)"),
    ("Googlebot", "Google", "buscador",
     "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"),
    ("Google-Extended", "Google", "entrenamiento", None),
    ("bingbot", "Microsoft", "buscador",
     "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)"),
    ("Applebot", "Apple", "buscador",
     "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_5) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.1.1 Safari/605.1.15 (Applebot/0.1; +http://www.apple.com/go/applebot)"),
    ("Applebot-Extended", "Apple", "entrenamiento", None),
    ("MistralAI-User", "Mistral", "visita",
     "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; MistralAI-User/1.0; +https://docs.mistral.ai/robots)"),
    ("DuckAssistBot", "DuckDuckGo", "visita",
     "DuckAssistBot/1.2; (+http://duckduckgo.com/duckassistbot.html)"),
    ("meta-externalagent", "Meta", "entrenamiento",
     "meta-externalagent/1.1 (+https://developers.facebook.com/docs/sharing/webmasters/crawler)"),
    ("Amazonbot", "Amazon", "indice",
     "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Amazonbot/0.1; +https://developer.amazon.com/support/amazonbot) Chrome/119.0.6045.214 Safari/537.36"),
    ("CCBot", "Common Crawl", "entrenamiento",
     "CCBot/2.0 (https://commoncrawl.org/faq/)"),
    ("Bytespider", "ByteDance", "entrenamiento",
     "Mozilla/5.0 (Linux; Android 5.0) AppleWebKit/537.36 (KHTML, like Gecko) Mobile Safari/537.36 (compatible; Bytespider; spider-feedback@bytedance.com)"),
]

# Texto tipico de las paginas de desafio de un cortafuegos.
DESAFIO = re.compile(
    r"just a moment|attention required|cf-chl|checking your browser|"
    r"verify you are human|captcha|access denied|request blocked",
    re.I,
)
MAX_BYTES = 3_000_000


class Texto(HTMLParser):
    """Texto visible de un HTML: lo que lee un bot que no ejecuta JavaScript."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.partes = []
        self.oculto = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "template", "svg"):
            self.oculto += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "template", "svg") and self.oculto:
            self.oculto -= 1

    def handle_data(self, data):
        if not self.oculto and data.strip():
            self.partes.append(data.strip())


def texto_visible(html):
    p = Texto()
    try:
        p.feed(html)
    except Exception:
        pass
    return " ".join(p.partes)


def pedir(url, ua, timeout):
    """Devuelve un dict con el resultado de una peticion GET."""
    req = urllib.request.Request(url, headers={
        "User-Agent": ua,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "es-ES,es;q=0.9,en;q=0.8",
    })
    r = {"estado": None, "error": None, "url_final": None, "bytes": 0,
         "palabras": 0, "desafio": False, "segundos": None, "html": ""}
    t0 = time.time()
    try:
        try:
            resp = urllib.request.urlopen(req, timeout=timeout)
        except urllib.error.HTTPError as e:
            resp = e  # un 403 tambien trae cuerpo y cabeceras
        r["estado"] = resp.getcode()
        r["url_final"] = resp.geturl()
        cuerpo = resp.read(MAX_BYTES)
        cod = (resp.headers.get("Content-Encoding") or "").lower()
        try:
            if cod == "gzip":
                cuerpo = gzip.decompress(cuerpo)
            elif cod == "deflate":
                cuerpo = zlib.decompress(cuerpo)
        except Exception:
            pass
        r["bytes"] = len(cuerpo)
        html = cuerpo.decode(resp.headers.get_content_charset() or "utf-8", "replace")
        r["html"] = html
        visible = texto_visible(html)
        r["palabras"] = len(visible.split())
        r["visible"] = visible
        r["desafio"] = bool(DESAFIO.search(html[:20000])) and r["palabras"] < 300
    except Exception as e:  # conexion cortada, tiempo agotado, TLS...
        r["error"] = "%s: %s" % (type(e).__name__, str(e)[:120])
    r["segundos"] = round(time.time() - t0, 2)
    return r


def veredicto(r, base):
    if r["error"]:
        return "bloqueado", "sin respuesta (%s)" % r["error"]
    if r["estado"] in (401, 403, 406, 409, 418, 429, 451) or (r["estado"] or 0) >= 500:
        return "bloqueado", "HTTP %s" % r["estado"]
    if r["desafio"]:
        return "bloqueado", "pagina de desafio"
    if r["estado"] != 200:
        return "revisar", "HTTP %s" % r["estado"]
    if base and base["palabras"] and r["palabras"] < 0.5 * base["palabras"]:
        return "revisar", "%d palabras frente a %d del navegador" % (r["palabras"], base["palabras"])
    return "ok", ""


def leer_robots(origen, timeout):
    r = pedir(origen + "/robots.txt", NAVEGADOR, timeout)
    if r["error"] or r["estado"] != 200:
        return None, "robots.txt no disponible (%s)" % (r["error"] or "HTTP %s" % r["estado"])
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(r["html"].splitlines())
    return rp, ""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("urls", nargs="+", help="URL completas a comprobar")
    ap.add_argument("--expect", action="append", default=[], metavar="TEXTO",
                    help="texto que debe estar en el HTML sin JavaScript (precio, limite...); se puede repetir")
    ap.add_argument("--extra", action="append", default=[], metavar="NOMBRE=USER-AGENT",
                    help="bot adicional; se puede repetir")
    ap.add_argument("--json", metavar="FICHERO", help="guarda el resultado completo en JSON")
    ap.add_argument("--timeout", type=float, default=20)
    ap.add_argument("--pausa", type=float, default=0.5, help="segundos entre peticiones")
    a = ap.parse_args()

    bots = list(BOTS)
    for e in a.extra:
        nombre, _, ua = e.partition("=")
        bots.append((nombre.strip(), "extra", "extra", ua.strip()))

    salida = {"fecha": time.strftime("%Y-%m-%d %H:%M"), "paginas": []}
    robots_cache = {}

    for url in a.urls:
        u = urlparse(url)
        origen = "%s://%s" % (u.scheme, u.netloc)
        if origen not in robots_cache:
            robots_cache[origen] = leer_robots(origen, a.timeout)
        rp, aviso_robots = robots_cache[origen]

        base = pedir(url, NAVEGADOR, a.timeout)
        visible = base.get("visible", "").lower()
        esperado = {t: (t.lower() in visible) for t in a.expect}
        pagina = {
            "url": url,
            "navegador": {k: base[k] for k in ("estado", "error", "url_final", "bytes", "palabras", "segundos")},
            "esperado_sin_js": esperado,
            "robots_aviso": aviso_robots,
            "bots": [],
        }

        print("\n## %s" % url)
        if base["error"] or base["estado"] != 200:
            # Si ni el navegador entra, el fallo es de la red de este equipo o de la URL,
            # no de los bots: probarlos daria una lista de bloqueos falsa.
            print("\nEl navegador de referencia no entra: %s.\nNo se prueban los bots en esta pagina: "
                  "el fallo es de la URL o de la red de este equipo (proxy, certificado), no un bloqueo a bots."
                  % (base["error"] or "HTTP %s" % base["estado"]))
            pagina["sin_referencia"] = True
            salida["paginas"].append(pagina)
            continue
        print("\nNavegador: HTTP %s, %d palabras de texto en el HTML sin JavaScript, %s s."
              % (base["estado"], base["palabras"], base["segundos"]))
        if base["palabras"] < 200:
            print("Aviso: menos de 200 palabras sin JavaScript. Es probable que el contenido se pinte "
                  "en el navegador y los bots de IA, que no ejecutan JavaScript, vean la pagina vacia.")
        for t, ok in esperado.items():
            print("- «%s» en el HTML sin JavaScript: %s" % (t, "si" if ok else "NO"))
        if aviso_robots:
            print("- %s" % aviso_robots)

        print("\n| Bot | Operador | Uso | robots.txt | Servidor | Detalle |")
        print("|---|---|---|---|---|---|")
        for nombre, operador, uso, ua in bots:
            permitido = None if rp is None else rp.can_fetch(nombre, url)
            fila = {"bot": nombre, "operador": operador, "uso": uso, "robots_permite": permitido}
            if ua is None:
                fila.update({"veredicto": "solo robots", "detalle": "solo existe como regla de robots.txt"})
            else:
                time.sleep(a.pausa)
                r = pedir(url, ua, a.timeout)
                v, detalle = veredicto(r, base)
                if v == "bloqueado" and nombre in ("Googlebot", "bingbot"):
                    # Muchos servidores rechazan a quien dice ser Googlebot desde una IP que no es de Google.
                    v = "revisar"
                    detalle += "; suele ser la verificacion de IP del buscador, no un bloqueo real: mirar Search Console"
                fila.update({"veredicto": v, "detalle": detalle, "estado": r["estado"],
                             "palabras": r["palabras"], "error": r["error"]})
            pagina["bots"].append(fila)
            rob = "?" if permitido is None else ("permite" if permitido else "PROHIBE")
            print("| %s | %s | %s | %s | %s | %s |"
                  % (nombre, operador, uso, rob, fila["veredicto"], fila["detalle"]))
        salida["paginas"].append(pagina)

    bloqueados = sorted({b["bot"] for p in salida["paginas"] for b in p["bots"] if b["veredicto"] == "bloqueado"})
    prohibidos = sorted({b["bot"] for p in salida["paginas"] for b in p["bots"] if b["robots_permite"] is False})
    sin_ref = [p["url"] for p in salida["paginas"] if p.get("sin_referencia")]
    print("\n## Resumen\n")
    if sin_ref:
        print("- Sin comprobar, porque ni el navegador de referencia pudo entrar: %s" % ", ".join(sin_ref))
    print("- Bloqueados por el servidor en alguna pagina: %s" % (", ".join(bloqueados) or "ninguno"))
    print("- Prohibidos por robots.txt en alguna pagina: %s" % (", ".join(prohibidos) or "ninguno"))
    print("- Prueba hecha por User-Agent desde este equipo, no desde las IP reales de cada bot: "
          "confirmar cualquier bloqueo en los logs o en el panel del CDN.")
    print("- El robots.txt se lee con el analizador de Python, que no entiende los comodines (* y $) "
          "en las rutas: si el fichero los usa, revisar esas reglas a mano.")

    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(salida, f, ensure_ascii=False, indent=2)
        print("\nResultado completo en %s" % a.json)


if __name__ == "__main__":
    sys.exit(main())
