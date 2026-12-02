#!/usr/bin/env python3
"""Calcula las metricas de AEO de una tanda de respuestas.

Lee de la carpeta del cliente:
  aeo.json          marca, alias, dominios y competidores seguidos
  consultas.csv     la lista de consultas (id, consulta, tipo, con_marca, ...)
  respuestas.jsonl  una linea por respuesta, ya anotada (campo "marcas")

Uso:
  python3 score.py --dir clientes/acme                 # ultima tanda, comparada con la anterior
  python3 score.py --dir clientes/acme --tanda 2026-11 --anterior 2026-10 --json metricas.json

El formato de los tres ficheros esta en references/medicion.md.
"""
import argparse
import csv
import json
import math
import os
import sys
from collections import Counter, defaultdict
from urllib.parse import urlparse


def dominio(url):
    try:
        h = urlparse(url if "//" in url else "//" + url).netloc.lower()
    except Exception:
        return ""
    return h[4:] if h.startswith("www.") else h


def es_de(dom, dominios):
    return any(dom == d or dom.endswith("." + d) for d in dominios)


def pct(x, n):
    return 100.0 * x / n if n else 0.0


def margen(p, n):
    """Dos errores estandar de un porcentaje: por debajo de esto, un cambio es ruido."""
    if not n:
        return 0.0
    q = p / 100.0
    return 200.0 * math.sqrt(max(q * (1 - q), 0.0001) / n)


def si(valor):
    return str(valor).strip().lower() in ("si", "sí", "true", "1", "yes", "x")


def cargar(carpeta):
    with open(os.path.join(carpeta, "aeo.json"), encoding="utf-8") as f:
        conf = json.load(f)
    with open(os.path.join(carpeta, "consultas.csv"), encoding="utf-8-sig", newline="") as f:
        consultas = {fila["id"].strip(): fila for fila in csv.DictReader(f)}
    respuestas = []
    with open(os.path.join(carpeta, "respuestas.jsonl"), encoding="utf-8") as f:
        for n, linea in enumerate(f, 1):
            linea = linea.strip()
            if not linea:
                continue
            try:
                respuestas.append(json.loads(linea))
            except ValueError as e:
                sys.exit("respuestas.jsonl, linea %d: no es JSON valido (%s)" % (n, e))
    return conf, consultas, respuestas


class Nombres:
    """Lleva cada forma de escribir una marca a un nombre unico."""

    def __init__(self, conf):
        self.marca = conf["marca"]["nombre"]
        self.dominios_marca = [dominio(d) for d in conf["marca"].get("dominios", [])]
        self.alias = {}
        self.seguidas = {self.marca}
        self.dominios_comp = {}
        for a in [self.marca] + conf["marca"].get("alias", []):
            self.alias[a.lower()] = self.marca
        for c in conf.get("competidores", []):
            self.seguidas.add(c["nombre"])
            for a in [c["nombre"]] + c.get("alias", []):
                self.alias[a.lower()] = c["nombre"]
            for d in c.get("dominios", []):
                self.dominios_comp[dominio(d)] = c["nombre"]
        self.vistos = {}

    def canon(self, nombre):
        k = nombre.strip().lower()
        if k in self.alias:
            return self.alias[k]
        return self.vistos.setdefault(k, nombre.strip())

    def tipo_dominio(self, dom):
        if es_de(dom, self.dominios_marca):
            return "propio"
        for d, nombre in self.dominios_comp.items():
            if dom == d or dom.endswith("." + d):
                return "competidor (%s)" % nombre
        return "tercero"


def resumen(resps, nombres):
    """Tasas de mencion, cita y recomendacion de la marca en un grupo de respuestas."""
    n = len(resps)
    menc = rec = cita = 0
    posiciones = []
    for r in resps:
        propias = [m for m in r["_marcas"] if m["nombre"] == nombres.marca]
        if propias:
            menc += 1
            pos = [m.get("posicion") for m in propias if isinstance(m.get("posicion"), (int, float))]
            if pos:
                posiciones.append(min(pos))
        if any(m.get("recomendada") for m in propias):
            rec += 1
        if any(es_de(dominio(u), nombres.dominios_marca) for u in r.get("citas") or []):
            cita += 1
    return {
        "n": n,
        "mencion": pct(menc, n),
        "cita": pct(cita, n),
        "recomendacion": pct(rec, n),
        "posicion_media": round(sum(posiciones) / len(posiciones), 1) if posiciones else None,
    }


def tabla(cabeceras, filas):
    out = ["| " + " | ".join(cabeceras) + " |", "|" + "---|" * len(cabeceras)]
    out += ["| " + " | ".join(str(c) for c in f) + " |" for f in filas]
    return "\n".join(out)


def fila_resumen(etiqueta, s, ant=None):
    def celda(clave):
        txt = "%.0f %%" % s[clave]
        if ant and ant["n"]:
            d = s[clave] - ant[clave]
            ruido = max(margen(s[clave], s["n"]), margen(ant[clave], ant["n"]))
            if round(d) == 0:
                txt += " (=)"
            else:
                txt += " (%+.0f%s)" % (d, "" if abs(d) > ruido else ", ruido")
        return txt
    pos = s["posicion_media"] if s["posicion_media"] is not None else "-"
    return [etiqueta, s["n"], celda("mencion"), celda("cita"), celda("recomendacion"), pos]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", required=True, help="carpeta del cliente")
    ap.add_argument("--tanda", help="tanda a puntuar (por defecto, la ultima)")
    ap.add_argument("--anterior", help="tanda con la que comparar (por defecto, la anterior si existe)")
    ap.add_argument("--json", metavar="FICHERO", help="guarda las metricas en JSON")
    ap.add_argument("--top", type=int, default=20, help="filas en las listas largas")
    a = ap.parse_args()

    conf, consultas, todas = cargar(a.dir)
    nombres = Nombres(conf)

    tandas = sorted({str(r.get("tanda", "")) for r in todas})
    if not tandas:
        sys.exit("respuestas.jsonl esta vacio")
    tanda = a.tanda or tandas[-1]
    if tanda not in tandas:
        sys.exit("No hay respuestas de la tanda %s. Tandas: %s" % (tanda, ", ".join(tandas)))
    previas = [t for t in tandas if t < tanda]
    anterior = a.anterior or (previas[-1] if previas else None)

    avisos = []
    sin_anotar = desconocidas = 0
    por_tanda = defaultdict(list)
    for r in todas:
        t = str(r.get("tanda", ""))
        if t not in (tanda, anterior):
            continue
        if "marcas" not in r or r["marcas"] is None:
            sin_anotar += t == tanda
            continue
        c = consultas.get(str(r.get("consulta_id", "")).strip())
        if c is None:
            desconocidas += t == tanda
            continue
        r["_consulta"] = c
        r["_con_marca"] = si(c.get("con_marca", ""))
        r["_marcas"] = [dict(m, nombre=nombres.canon(m["nombre"])) for m in r["marcas"] if m.get("nombre")]
        por_tanda[t].append(r)
    if sin_anotar:
        avisos.append("%d respuestas de la tanda no tienen el campo «marcas» (sin anotar) y no cuentan." % sin_anotar)
    if desconocidas:
        avisos.append("%d respuestas apuntan a una consulta que no esta en consultas.csv y no cuentan." % desconocidas)

    actual = por_tanda[tanda]
    if not actual:
        sys.exit("La tanda %s no tiene respuestas anotadas." % tanda)
    previo = por_tanda.get(anterior, []) if anterior else []
    desc = [r for r in actual if not r["_con_marca"]]
    desc_prev = [r for r in previo if not r["_con_marca"]]
    con_marca = [r for r in actual if r["_con_marca"]]

    out = []
    datos = {"tanda": tanda, "anterior": anterior, "marca": nombres.marca}
    out.append("# Metricas AEO · %s · tanda %s" % (nombres.marca, tanda))
    out.append("")
    out.append("%d respuestas anotadas: %d de descubrimiento (consultas sin marca) y %d con marca."
               % (len(actual), len(desc), len(con_marca)))
    if anterior:
        out.append("Entre parentesis, el cambio en puntos frente a la tanda %s; «ruido» es un cambio "
                   "menor que el margen de error de la muestra." % anterior)
    for av in avisos:
        out.append("Aviso: " + av)

    # 1. Descubrimiento
    cab = ["", "Respuestas", "Mencion", "Cita", "Recomendacion", "Posicion media"]
    total = resumen(desc, nombres)
    total_prev = resumen(desc_prev, nombres) if desc_prev else None
    filas = [fila_resumen("**Total**", total, total_prev)]
    datos["descubrimiento"] = {"total": total, "cortes": {}}

    def grupo(r, clave):
        if clave == "motor":
            return "%s (%s)" % (r.get("motor", "?"), r.get("superficie", "api"))
        if clave == "pais":
            return r.get("pais") or r["_consulta"].get("pais") or "?"
        return (r["_consulta"].get(clave) or "?").strip() or "?"

    def por(clave, base, base_prev):
        g, gp = defaultdict(list), defaultdict(list)
        for r in base:
            g[grupo(r, clave)].append(r)
        for r in base_prev:
            gp[grupo(r, clave)].append(r)
        res = {}
        fs = []
        for k in sorted(g):
            s = resumen(g[k], nombres)
            res[k] = s
            fs.append(fila_resumen(k, s, resumen(gp[k], nombres) if gp.get(k) else None))
        return res, fs

    res, fs = por("motor", desc, desc_prev)
    datos["descubrimiento"]["cortes"]["motor"] = res
    out += ["", "## Descubrimiento: consultas sin marca", "", tabla(cab, filas + fs)]
    for clave, titulo in (("tipo", "Por tipo de consulta"), ("pais", "Por pais"),
                          ("persona", "Por persona"), ("lenguaje", "Por lenguaje")):
        res, fs = por(clave, desc, desc_prev)
        if len(res) > 1:
            datos["descubrimiento"]["cortes"][clave] = res
            out += ["", "### %s" % titulo, "", tabla(cab, fs)]

    # 2. Cuota de voz
    menc, rec = Counter(), Counter()
    for r in desc:
        for nombre in {m["nombre"] for m in r["_marcas"]}:
            menc[nombre] += 1
        for nombre in {m["nombre"] for m in r["_marcas"] if m.get("recomendada")}:
            rec[nombre] += 1
    tm, tr = sum(menc.values()), sum(rec.values())
    filas, voz = [], []
    for nombre, n in menc.most_common(a.top):
        seguida = "si" if nombre in nombres.seguidas else "NO"
        etiqueta = "**%s**" % nombre if nombre == nombres.marca else nombre
        filas.append([etiqueta, n, "%.0f %%" % pct(n, tm), rec[nombre], "%.0f %%" % pct(rec[nombre], tr), seguida])
        voz.append({"marca": nombre, "menciones": n, "cuota_menciones": pct(n, tm),
                    "recomendaciones": rec[nombre], "cuota_recomendaciones": pct(rec[nombre], tr),
                    "seguida": nombre in nombres.seguidas})
    datos["cuota_de_voz"] = voz
    out += ["", "## Cuota de voz en descubrimiento", "",
            tabla(["Marca", "Respuestas que la nombran", "Cuota de menciones",
                   "Respuestas que la recomiendan", "Cuota de recomendaciones", "Seguida"], filas)]
    nuevos = [v["marca"] for v in voz if not v["seguida"]]
    if nuevos:
        out += ["", "Competidores que no estaban en aeo.json: %s." % ", ".join(nuevos)]

    # 3. Consultas: huecos y perdidas
    por_consulta = defaultdict(list)
    for r in desc:
        por_consulta[r["_consulta"]["id"].strip()].append(r)
    huecos, perdidas = [], []
    for cid, rs in por_consulta.items():
        n = len(rs)
        nadie = sum(1 for r in rs if not any(m.get("recomendada") for m in r["_marcas"]))
        propia = sum(1 for r in rs if any(m.get("recomendada") and m["nombre"] == nombres.marca for m in r["_marcas"]))
        rivales = Counter()
        for r in rs:
            for nombre in {m["nombre"] for m in r["_marcas"] if m.get("recomendada") and m["nombre"] != nombres.marca}:
                rivales[nombre] += 1
        texto = rs[0]["_consulta"].get("consulta", "")
        if nadie * 2 >= n:
            huecos.append((nadie / n, cid, texto, n))
        elif propia == 0 and rivales:
            perdidas.append((sum(rivales.values()), cid, texto, n,
                             ", ".join("%s (%d)" % kv for kv in rivales.most_common(3))))
    huecos.sort(reverse=True)
    perdidas.sort(reverse=True)
    datos["consultas_sin_recomendacion"] = [{"id": c, "consulta": t, "respuestas": n, "sin_recomendacion": round(p, 2)}
                                            for p, c, t, n in huecos]
    datos["consultas_perdidas"] = [{"id": c, "consulta": t, "respuestas": n, "recomendados": riv}
                                   for _, c, t, n, riv in perdidas]
    out += ["", "## Consultas donde nadie sale recomendado", ""]
    out.append(tabla(["Id", "Consulta", "Respuestas", "Sin recomendacion"],
                     [[c, t, n, "%.0f %%" % (100 * p)] for p, c, t, n in huecos[:a.top]])
               if huecos else "Ninguna.")
    out += ["", "## Consultas donde se recomienda a otros y nunca a la marca", ""]
    out.append(tabla(["Id", "Consulta", "Respuestas", "Recomendados"],
                     [[c, t, n, riv] for _, c, t, n, riv in perdidas[:a.top]])
               if perdidas else "Ninguna.")

    # 4. Citas
    doms, urls = Counter(), Counter()
    propias_sin_rec = Counter()
    for r in actual:
        citas = list(dict.fromkeys(r.get("citas") or []))
        for d in {dominio(u) for u in citas if dominio(u)}:
            doms[d] += 1
        for u in citas:
            urls[u] += 1
        recomendada = any(m.get("recomendada") and m["nombre"] == nombres.marca for m in r["_marcas"])
        if not r["_con_marca"] and not recomendada:
            for u in citas:
                if es_de(dominio(u), nombres.dominios_marca):
                    propias_sin_rec[u] += 1
    datos["dominios_citados"] = [{"dominio": d, "respuestas": n, "tipo": nombres.tipo_dominio(d)}
                                 for d, n in doms.most_common(a.top)]
    datos["urls_citadas"] = [{"url": u, "veces": n} for u, n in urls.most_common(a.top)]
    datos["propias_citadas_sin_recomendacion"] = [{"url": u, "veces": n} for u, n in propias_sin_rec.most_common()]
    out += ["", "## Dominios mas citados", ""]
    out.append(tabla(["Dominio", "Respuestas que lo citan", "% de respuestas", "Tipo"],
                     [[d, n, "%.0f %%" % pct(n, len(actual)), nombres.tipo_dominio(d)]
                      for d, n in doms.most_common(a.top)])
               if doms else "Ninguna respuesta trae citas.")
    out += ["", "## URL mas citadas", ""]
    out.append(tabla(["URL", "Veces"], [[u, n] for u, n in urls.most_common(a.top)]) if urls else "Ninguna.")
    out += ["", "## Paginas propias citadas en respuestas que no recomiendan a la marca", ""]
    out.append(tabla(["URL", "Veces"], [[u, n] for u, n in propias_sin_rec.most_common(a.top)])
               if propias_sin_rec else "Ninguna.")

    # 5. Consultas con marca: exactitud
    errores = []
    con_error = 0
    for r in con_marca:
        errs = r.get("errores") or []
        con_error += bool(errs)
        for e in errs:
            errores.append([r["_consulta"]["id"], r.get("motor", "?"), e.get("dato", ""),
                            e.get("correcto", ""), e.get("fuente", "")])
    datos["con_marca"] = {"respuestas": len(con_marca), "con_error": con_error,
                          "errores": [dict(zip(["consulta", "motor", "dato", "correcto", "fuente"], e)) for e in errores]}
    out += ["", "## Consultas con marca: exactitud", ""]
    if con_marca:
        out.append("%d de %d respuestas con marca traen algun dato falso (%.0f %%)."
                   % (con_error, len(con_marca), pct(con_error, len(con_marca))))
        if errores:
            out += ["", tabla(["Consulta", "Motor", "Dato falso", "Dato correcto", "Fuente del error"], errores)]
    else:
        out.append("La tanda no tiene consultas con marca.")

    print("\n".join(out))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
