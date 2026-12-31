"""Comprueba el curso en Python real y genera ../index.html.   Uso: python construir.py"""
import builtins, contextlib, io, itertools, json, pathlib, sys
from lecciones import UNIDADES

AQUI = pathlib.Path(__file__).parent
FUNCION = type(lambda: 0)
errores, comprobadas = [], 0


def ejecuta(codigo, resp=()):
    """Devuelve (salida, traza). Cada paso de la traza: [línea, variables después, salida después]."""
    sale, resp, traza, vueltas = io.StringIO(), list(resp), [], 0

    def entrada(pregunta=""):
        r = resp.pop(0)
        sale.write(f"{pregunta}{r}\n")
        return r

    def foto(marco):
        v = {**marco.f_globals, **marco.f_locals}
        return {k: json.dumps(x, ensure_ascii=False) if not isinstance(x, bool) else str(x)
                for k, x in v.items() if not k.startswith("__") and not isinstance(x, FUNCION)}

    def cierra(marco):
        if traza and traza[-1][1] is None:
            traza[-1][1:] = [foto(marco), sale.getvalue()]

    def mira(marco, evento, _):
        nonlocal vueltas
        if marco.f_code.co_filename != "alumno":
            return None
        if evento == "line":
            vueltas += 1
            if vueltas > 500:
                raise RuntimeError("bucle infinito")
            cierra(marco)
            traza.append([marco.f_lineno - 1, None, None])
        elif evento == "return" and marco.f_code.co_name == "<module>":
            cierra(marco)
        return mira

    try:
        programa = compile(codigo, "alumno", "exec")
        with contextlib.redirect_stdout(sale):
            sys.settrace(mira)
            try:
                exec(programa, {"__builtins__": {**vars(builtins), "input": entrada}})
            finally:
                sys.settrace(None)
    except Exception as e:
        return "ERROR " + type(e).__name__, traza
    return sale.getvalue().rstrip("\n"), traza


def comprueba(ok, *que):
    global comprobadas
    comprobadas += 1
    if not ok:
        errores.append(que)


for u in UNIDADES:
    for l in u["lecciones"]:
        for d in l["demos"]:
            sale, traza = ejecuta("\n".join(d["cod"]), d.get("resp", ()))
            comprueba(not sale.startswith("ERROR"), l["id"], "la demo falla", sale)
            comprueba(len(traza) == len(d["pasos"]), l["id"], "pasos", len(d["pasos"]), "líneas ejecutadas", [t[0] + 1 for t in traza])
            d["traza"] = traza
        for e in l["ej"]:
            donde = (l["id"], e["q"])

            def sale_de(codigo):
                s = ejecuta(codigo, e.get("resp", ()))[0]
                return s.split("\n")[-1] if e.get("ultima") and not s.startswith("ERROR") else s

            if e["t"] == "elige" and not e.get("libre"):
                comprueba(sale_de(e["cod"]) == e["ops"][0][0], *donde, sale_de(e["cod"]))
            elif e["t"] == "escribe":
                comprueba(sale_de(e["cod"]) == e["bien"], *donde, sale_de(e["cod"]))
            elif e["t"] == "hueco":
                bien = sale_de(e["cod"].replace("___", e["ops"][0][0]))
                comprueba(not bien.startswith("ERROR") and bien == e.get("sale", bien), *donde, bien)
                for o in e["ops"][1:]:
                    if not e.get("libre"):
                        comprueba(sale_de(e["cod"].replace("___", o[0])) != bien, *donde, "también vale", o[0])
            elif e["t"] == "caza":
                comprueba(sale_de("\n".join(e["lin"])).startswith("ERROR"), *donde, "no falla")
                arreglado = e["lin"][:]
                arreglado[e["bien"]] = e["arreglo"]
                comprueba(not sale_de("\n".join(arreglado)).startswith("ERROR"), *donde, "el arreglo falla")
            elif e["t"] == "ordena":
                valen = [p for p in itertools.permutations(e["lineas"]) if sale_de("\n".join(p)) == e["sale"]]
                comprueba(valen == [tuple(e["lineas"])], *donde, "órdenes válidos", valen)

print(comprobadas, "comprobaciones,", len(errores), "errores")
for x in errores:
    print("  ", *x)
if errores:
    sys.exit(1)

html = (AQUI / "plantilla.html").read_text(encoding="utf-8")
datos = json.dumps(UNIDADES, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = html.replace("/*FUENTES*/", (AQUI / "fuentes.css").read_text(encoding="utf-8")).replace("/*CURSO*/[]", datos)
(AQUI.parent / "index.html").write_text(html, encoding="utf-8", newline="\n")
print("index.html generado,", len(html) // 1024, "KB")
