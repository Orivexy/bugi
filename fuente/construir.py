"""Comprueba todo el contenido en Python real y genera la web en cada idioma.   Uso: python construir.py [archivo de soluciones] [idiomas]"""
import concurrent.futures, copy, hashlib, itertools, json, pathlib, re, shutil, sys
from motor import corre
import lecciones, mas_lecciones
from niveles import JARDIN, RETOS, DIARIO, BICHOS
import mas_niveles
from mas_niveles import PROYECTOS, SUELTA
from traduce import Traductor, tabla

AQUI = pathlib.Path(__file__).parent
WEB = AQUI.parent
CONTENIDO = {"CURSO": lecciones.UNIDADES + mas_lecciones.UNIDADES, "JARDIN": JARDIN + mas_niveles.JARDIN, "RETOS": RETOS + mas_niveles.RETOS,
             "DIARIO": DIARIO, "BICHOS": BICHOS, "PROYECTOS": PROYECTOS, "SUELTA": SUELTA}
RUTAS = {"es": "", "en": "en/", "pt": "pt/", "fr": "fr/"}
DIRECCION = "https://orivexy.github.io/bugi/"

# Precio de cada plan en euros: al mes, al año y una sola vez. Cambios oficiales del Banco Central Europeo.
PRECIOS, FECHA = [4.99, 29.99, 59.99], "2026-12-30"
CAMBIO = {"EUR": 1, "USD": 1.0597, "GBP": 0.83448, "CHF": 0.9210, "CAD": 1.5303, "BRL": 6.0104, "MXN": 21.1184}
PAISES = {"es": [["ES", "España", "EUR"], ["MX", "México", "MXN"], ["US", "Estados Unidos", "USD"]],
          "en": [["US", "United States", "USD"], ["GB", "United Kingdom", "GBP"], ["IE", "Ireland", "EUR"], ["CA", "Canada", "CAD"]],
          "pt": [["BR", "Brasil", "BRL"], ["PT", "Portugal", "EUR"]],
          "fr": [["FR", "France", "EUR"], ["CA", "Canada", "CAD"], ["CH", "Suisse", "CHF"], ["BE", "Belgique", "EUR"]]}


def precio(euros, moneda):
    if moneda == "EUR":
        return euros
    x = euros * CAMBIO[moneda]
    return round(x) if moneda == "MXN" else round(round(x * 10) / 10 - 0.01, 2)


errores, comprobadas = [], 0


def comprueba(ok, *que):
    global comprobadas
    comprobadas += 1
    if not ok:
        errores.append(que)


def sale_de(codigo, resp=(), ultima=False, limite=600):
    r = corre(codigo, resp, limite=limite, pasos=0)
    if r["error"]:
        return "ERROR " + r["error"]["tipo"]
    return r["salida"].split("\n")[-1] if ultima else r["salida"]


def caza(e, *donde):
    r = corre("\n".join(e["lin"]), e.get("resp", ()), pasos=0)
    comprueba(r["error"], *donde, "no falla")
    e["bicho"] = r["error"]["bicho"] if r["error"] else None
    bien = e["lin"][:]
    bien[e["bien"]] = e["arreglo"]
    s = sale_de("\n".join(bien), e.get("resp", ()))
    comprueba(not s.startswith("ERROR"), *donde, "el arreglo falla", s)


def distancia(a, b):
    f = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        f, g = [i], f
        for j, y in enumerate(b, 1):
            f.append(min(g[j] + 1, f[-1] + 1, g[j - 1] + (x != y)))
    return f[-1]


def revisa(contenido, nombres):
    """Ejecuta todo el contenido de un idioma y le añade lo que se calcula: trazas, salidas y bichos."""
    UNIDADES, JARDIN, RETOS, DIARIO, BICHOS, PROYECTOS, SUELTA = (contenido[k] for k in ("CURSO", "JARDIN", "RETOS", "DIARIO", "BICHOS", "PROYECTOS", "SUELTA"))
    for u in UNIDADES:
        for l in u["lecciones"]:
            for d in l["demos"]:
                r = corre("\n".join(d["cod"]), d.get("resp", ()))
                comprueba(not r["error"], l["id"], "la demo falla", r["error"])
                comprueba(len(r["traza"]) == len(d["pasos"]), l["id"], "pasos", len(d["pasos"]), "líneas ejecutadas", [t[0] + 1 for t in r["traza"]])
                d["traza"] = r["traza"]
            for e in l["ej"]:
                donde = (l["id"], e["q"])
                sale = lambda c: sale_de(c, e.get("resp", ()), e.get("ultima"))
                if e["t"] == "elige" and not e.get("libre"):
                    comprueba(sale(e["cod"]) == e["ops"][0][0], *donde, sale(e["cod"]))
                elif e["t"] == "escribe":
                    comprueba(sale(e["cod"]) == e["bien"], *donde, sale(e["cod"]))
                    comprueba(all(k == k.lower() and k != e["bien"].lower() for k in e["fallos"]), *donde, "claves de fallos")
                elif e["t"] == "hueco":
                    bien = sale(e["cod"].replace("___", e["ops"][0][0]))
                    comprueba(not bien.startswith("ERROR") and bien == e.get("sale", bien), *donde, bien)
                    for o in e["ops"][1:]:
                        if not e.get("libre"):
                            comprueba(sale(e["cod"].replace("___", o[0])) != bien, *donde, "también vale", o[0])
                elif e["t"] == "caza":
                    caza(e, *donde)
                elif e["t"] == "ordena":
                    valen = [p for p in itertools.permutations(e["lineas"]) if sale("\n".join(p)) == e["sale"]]
                    comprueba(valen == [tuple(e["lineas"])], *donde, "órdenes válidos", valen)
                if "ops" in e:
                    comprueba(all(len(o) == 2 for o in e["ops"][1:]) and len({o[0] for o in e["ops"]}) == 3, *donde, "opciones")

    niveles = [j for g in JARDIN for j in g["niveles"]]
    retos = [t for g in RETOS for t in g["retos"]]
    for n, j in enumerate(niveles):
        r = corre(j["solucion"], mapa=j["mapa"], nombres=nombres)
        comprueba(not r["error"] and r["jardin"]["ganado"], "jardín", n + 1, j["nombre"], r["error"], r["jardin"])
        comprueba(len({len(f) for f in j["mapa"]}) == 1, "jardín", n + 1, "mapa irregular")
        comprueba(not corre(j["inicio"] or "x = 1", mapa=j["mapa"], nombres=nombres)["jardin"]["ganado"], "jardín", n + 1, "ya está resuelto")
        j["oro"] = len([x for x in j["solucion"].split("\n") if x.strip()])
    pasos = [t for p in PROYECTOS for t in p["pasos"]]
    for t in retos + pasos:
        for p in t["pruebas"]:
            r = corre(t["solucion"] + "\n" + p.get("tras", ""), p.get("resp", ()))
            comprueba(not r["error"] and r["impreso"], "reto", t["nombre"], r["error"])
            p["espera"] = r["impreso"]
        comprueba(any(corre(t["inicio"] + "\n" + p.get("tras", ""), p.get("resp", ()))["impreso"] != p["espera"] for p in t["pruebas"]), "reto", t["nombre"], "ya está resuelto")
    for s in SUELTA:
        comprueba(not corre(s["cod"])["error"], "suelta", s["id"], "no funciona de salida")
        comprueba(distancia(s["cod"], s["solucion"]) == 1, "suelta", s["id"], "más de un carácter")
        r = corre(s["solucion"])
        comprueba(r["error"] and r["error"]["bicho"] == s["id"], "suelta", s["id"], r["error"])
    for b in BICHOS:
        mapa = [">#"] if b["id"] == "piedra" else None
        r = corre(b["mal"], mapa=mapa, nombres=nombres)
        comprueba(r["error"] and r["error"]["bicho"] == b["id"], "bicho", b["nombre"], r["error"])
        comprueba(not corre(b["bien"], mapa=mapa, nombres=nombres)["error"], "bicho", b["nombre"], "el arreglo falla")
        b["mensaje"] = "" if b["id"] in ("bucle", "piedra") else f'{r["error"]["tipo"]}: {r["error"]["detalle"]}'
    for d in DIARIO:
        caza(d, "diario", d["lin"][0])

    ids = [l["id"] for u in UNIDADES for l in u["lecciones"]] + [t["id"] for t in retos + pasos]
    comprueba(len(ids) == len(set(ids)) and not any("-" in i for i in ids), "ids repetidos")
    n_ej = sum(len(l["ej"]) for u in UNIDADES for l in u["lecciones"])
    salen = {e["bicho"] for u in UNIDADES for l in u["lecciones"] for e in l["ej"] if e["t"] == "caza"} | {d["bicho"] for d in DIARIO}
    comprueba(salen <= {b["id"] for b in BICHOS}, "bicho sin ficha", salen)
    resumen = f'{sum(len(u["lecciones"]) for u in UNIDADES)} lecciones, {n_ej} ejercicios, {len(niveles)} jardines, {len(retos)} retos, {len(pasos)} pasos de proyecto, {len(SUELTA)} sueltas, {len(DIARIO)} bugs del día'
    soluciones = {"jardin": [j["solucion"] for j in niveles], "retos": {t["id"]: t["solucion"] for t in retos}, "pasos": {t["id"]: t["solucion"] for t in pasos}, "suelta": [s["solucion"] for s in SUELTA], "bichos": {b["id"]: b["mal"] for b in BICHOS}, "cazas": [["\n".join(e["lin"]), e.get("resp", []), e["bicho"]] for e in [x for u in UNIDADES for l in u["lecciones"] for x in l["ej"] if x["t"] == "caza"] + DIARIO]}
    for x in niveles + retos + pasos + SUELTA:
        del x["solucion"]

    return resumen, soluciones


aplica = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def pagina(idioma, contenido, nombres, version):
    html = (AQUI / "plantilla.html").read_text(encoding="utf-8")
    if idioma != "es":
        frases, original = tabla("interfaz.txt", idioma), html
        for f in sorted(frases, key=len, reverse=True):
            comprueba(f in original, "interfaz", "no está en la plantilla", f)
            html = html.replace(f, frases[f])
    ruta = RUTAS[idioma]
    precios = {idioma: [[*p, [precio(e, p[2]) for e in PRECIOS]] for p in PAISES[idioma]], "base": PRECIOS, "fecha": FECHA}
    alternas = "\n".join(f'<link rel="alternate" hreflang="{i}" href="{DIRECCION}{r}">' for i, r in [*RUTAS.items(), ("x-default", "")])
    valores = {"/*FUENTES*/": (AQUI / "fuentes.css").read_text(encoding="utf-8"), "/*VERSION*/": version, "/*IDIOMA*/": idioma, "/*BASE*/": "../" if ruta else "",
               "/*NOMBRES*/{}": aplica(nombres), "/*PRECIOS*/{}": aplica(precios), "/*RUTA*/": ruta, "/*ALTERNAS*/": alternas, **{f"/*{k}*/[]": aplica(v) for k, v in contenido.items()}}
    for marca, valor in valores.items():
        assert marca in html, marca
        html = html.replace(marca, valor)
    resto = re.findall(r"/\*[A-Z]+\*/", html)
    assert not resto, resto
    destino = WEB / ruta / "index.html"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(html, encoding="utf-8", newline="\n")
    return f"{ruta}index.html, {len(html.encode()) // 1024} KB"


def genera(idioma):
    """Comprueba y escribe un idioma. Cada uno corre en su propio proceso."""
    contenido, nombres = copy.deepcopy(CONTENIDO), {}
    if idioma != "es":
        t = Traductor(idioma)
        contenido, nombres = t.pasa(contenido), t.nombres
        for u in contenido["CURSO"]:
            for l in u["lecciones"]:
                l["icono"] = l["icono"].replace("¿", "")
        comprueba(not t.faltan, "sin traducir", len(t.faltan), list(t.faltan)[:5])
    resumen, soluciones = revisa(contenido, nombres)
    version = hashlib.sha256((AQUI / "motor.py").read_bytes() + (AQUI / "trabajador.mjs").read_bytes()).hexdigest()[:8]
    hecha = "" if errores else pagina(idioma, contenido, nombres, version)
    return idioma, resumen, comprobadas, errores, hecha, soluciones


if __name__ == "__main__":
    (WEB / "python").mkdir(exist_ok=True)
    for archivo in ("motor.py", "trabajador.mjs"):
        shutil.copy(AQUI / archivo, WEB / "python" / archivo)
    idiomas = sys.argv[2].split(",") if len(sys.argv) > 2 else list(RUTAS)
    with concurrent.futures.ProcessPoolExecutor(len(idiomas)) as grupo:
        hechos = list(grupo.map(genera, idiomas))
    print(hechos[0][1])
    for idioma, _, n, mal, hecha, _ in hechos:
        print(f"{idioma}: {n} comprobaciones, {len(mal)} errores. {hecha}")
        for x in mal:
            print("  ", *x)
    # Las soluciones no van a la web; se guardan aparte para probarla
    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps({h[0]: h[5] for h in hechos}, ensure_ascii=False), encoding="utf-8")
    if any(h[3] for h in hechos):
        sys.exit(1)
