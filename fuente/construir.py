"""Comprueba todo el contenido en Python real y genera la web.   Uso: python construir.py"""
import hashlib, itertools, json, pathlib, shutil, sys
from motor import corre
import lecciones, mas_lecciones
from niveles import JARDIN, RETOS, DIARIO, BICHOS
import mas_niveles
from mas_niveles import PROYECTOS, SUELTA
JARDIN = JARDIN + mas_niveles.JARDIN
RETOS = RETOS + mas_niveles.RETOS

AQUI = pathlib.Path(__file__).parent
WEB = AQUI.parent
UNIDADES = lecciones.UNIDADES + mas_lecciones.UNIDADES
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
    r = corre(j["solucion"], mapa=j["mapa"])
    comprueba(not r["error"] and r["jardin"]["ganado"], "jardín", n + 1, j["nombre"], r["error"], r["jardin"])
    comprueba(len({len(f) for f in j["mapa"]}) == 1, "jardín", n + 1, "mapa irregular")
    comprueba(not corre(j["inicio"] or "x = 1", mapa=j["mapa"])["jardin"]["ganado"], "jardín", n + 1, "ya está resuelto")
    j["oro"] = len([x for x in j["solucion"].split("\n") if x.strip()])
pasos = [t for p in PROYECTOS for t in p["pasos"]]
for t in retos + pasos:
    for p in t["pruebas"]:
        r = corre(t["solucion"] + "\n" + p.get("tras", ""), p.get("resp", ()))
        comprueba(not r["error"] and r["impreso"], "reto", t["nombre"], r["error"])
        p["espera"] = r["impreso"]
    comprueba(any(corre(t["inicio"] + "\n" + p.get("tras", ""), p.get("resp", ()))["impreso"] != p["espera"] for p in t["pruebas"]), "reto", t["nombre"], "ya está resuelto")
def distancia(a, b):
    f = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        f, g = [i], f
        for j, y in enumerate(b, 1):
            f.append(min(g[j] + 1, f[-1] + 1, g[j - 1] + (x != y)))
    return f[-1]


for s in SUELTA:
    comprueba(not corre(s["cod"])["error"], "suelta", s["id"], "no funciona de salida")
    comprueba(distancia(s["cod"], s["solucion"]) == 1, "suelta", s["id"], "más de un carácter")
    r = corre(s["solucion"])
    comprueba(r["error"] and r["error"]["bicho"] == s["id"], "suelta", s["id"], r["error"])
for b in BICHOS:
    mapa = [">#"] if b["id"] == "piedra" else None
    r = corre(b["mal"], mapa=mapa)
    comprueba(r["error"] and r["error"]["bicho"] == b["id"], "bicho", b["nombre"], r["error"])
    comprueba(not corre(b["bien"], mapa=mapa)["error"], "bicho", b["nombre"], "el arreglo falla")
    b["mensaje"] = "" if b["id"] in ("bucle", "piedra") else f'{r["error"]["tipo"]}: {r["error"]["detalle"]}'
for d in DIARIO:
    caza(d, "diario", d["lin"][0])

ids = [l["id"] for u in UNIDADES for l in u["lecciones"]] + [t["id"] for t in retos + pasos]
comprueba(len(ids) == len(set(ids)) and not any("-" in i for i in ids), "ids repetidos")
n_ej = sum(len(l["ej"]) for u in UNIDADES for l in u["lecciones"])
print(f'{sum(len(u["lecciones"]) for u in UNIDADES)} lecciones, {n_ej} ejercicios, {len(niveles)} jardines, {len(retos)} retos, {len(pasos)} pasos de proyecto, {len(SUELTA)} sueltas, {len(DIARIO)} bugs del día')
salen = {e["bicho"] for u in UNIDADES for l in u["lecciones"] for e in l["ej"] if e["t"] == "caza"} | {d["bicho"] for d in DIARIO}
comprueba(salen <= {b["id"] for b in BICHOS}, "bicho sin ficha", salen)
print("bichos fuera de las cazas:", {b["id"] for b in BICHOS} - salen)
print(comprobadas, "comprobaciones,", len(errores), "errores")
for x in errores:
    print("  ", *x)
if errores:
    sys.exit(1)

# Las soluciones no van a la web; se guardan aparte para probarla
if len(sys.argv) > 1:
    pathlib.Path(sys.argv[1]).write_text(json.dumps({"jardin": [j["solucion"] for j in niveles], "retos": {t["id"]: t["solucion"] for t in retos}, "pasos": {t["id"]: t["solucion"] for t in pasos}, "suelta": [s["solucion"] for s in SUELTA], "bichos": {b["id"]: b["mal"] for b in BICHOS}, "cazas": [["\n".join(e["lin"]), e.get("resp", []), e["bicho"]] for e in [x for u in UNIDADES for l in u["lecciones"] for x in l["ej"] if x["t"] == "caza"] + DIARIO]}, ensure_ascii=False), encoding="utf-8")
for x in niveles + retos + pasos + SUELTA:
    del x["solucion"]

html = (AQUI / "plantilla.html").read_text(encoding="utf-8")
(WEB / "python").mkdir(exist_ok=True)
shutil.copy(AQUI / "motor.py", WEB / "python" / "motor.py")
shutil.copy(AQUI / "trabajador.mjs", WEB / "python" / "trabajador.mjs")
version = hashlib.sha256((AQUI / "motor.py").read_bytes() + (AQUI / "trabajador.mjs").read_bytes()).hexdigest()[:8]
aplica = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
for marca, valor in (("/*FUENTES*/", (AQUI / "fuentes.css").read_text(encoding="utf-8")), ("/*CURSO*/[]", aplica(UNIDADES)),
                     ("/*JARDIN*/[]", aplica(JARDIN)), ("/*RETOS*/[]", aplica(RETOS)), ("/*PROYECTOS*/[]", aplica(PROYECTOS)), ("/*SUELTA*/[]", aplica(SUELTA)), ("/*DIARIO*/[]", aplica(DIARIO)), ("/*BICHOS*/[]", aplica(BICHOS)), ("/*VERSION*/", version)):
    assert html.count(marca) == 1, marca
    html = html.replace(marca, valor)
(WEB / "index.html").write_text(html, encoding="utf-8", newline="\n")
print("index.html generado,", len(html.encode()) // 1024, "KB")
