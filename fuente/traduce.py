"""Pasa el curso a otro idioma: los textos salen de idiomas/<idioma>.json y el código, de idiomas/codigo.txt."""
import json, pathlib, re

CARPETA = pathlib.Path(__file__).parent / "idiomas"
COLUMNA = {"en": 1, "pt": 2, "fr": 3}
PROSA = {"nombre", "tema", "idea", "q", "si", "no", "texto", "pista", "pide", "que", "arregla"}
CODIGO = {"cod", "lin", "lineas", "arreglo", "solucion", "inicio", "tras", "resp", "mal", "bien", "sale"}
AJUSTES = json.loads((CARPETA / "ajustes.json").read_text(encoding="utf-8"))
ORDENES = "avanza derecha izquierda come salta pinta lee libre hay_hoja hay_charco hay_cartel".split()


def tabla(archivo, idioma):
    filas = [l.split("¦") for l in (CARPETA / archivo).read_text(encoding="utf-8").splitlines() if l and l[0] != "#"]
    mal = [f for f in filas if len(f) != 4] or [k for k in {f[0] for f in filas} if sum(f[0] == k for f in filas) > 1]
    assert not mal, (archivo, mal)
    return {f[0]: f[COLUMNA[idioma]] for f in filas}


def cambiador(mapa):
    # Una palabra acaba donde empieza el hueco de un ejercicio: iva___10
    borde = lambda k: (r"(?:(?<=___)|(?<!\w))" if re.match(r"\w", k) else "") + re.escape(k) + (r"(?=___|\W|$)" if re.search(r"\w$", k) else "")
    patron = re.compile("|".join(borde(k) for k in sorted(mapa, key=len, reverse=True)))
    return lambda t: patron.sub(lambda m: mapa[m[0]], t)


class Traductor:
    def __init__(self, idioma):
        self.idioma = idioma
        self.textos = json.loads((CARPETA / f"{idioma}.json").read_text(encoding="utf-8"))
        self.codigo = tabla("codigo.txt", idioma)
        self.nombres = {k: self.codigo[k] for k in ORDENES}
        self.general = cambiador(self.codigo)
        self.faltan = set()

    def ajuste(self, donde):
        extra = next((m for k, m in AJUSTES[self.idioma].items() if donde == k or donde.startswith(k + "_")), None)
        if not extra:
            return self.general
        letras = {k: v for k, v in extra.items() if len(k) == 1}
        cambia = cambiador({**self.codigo, **{k: v for k, v in extra.items() if len(k) > 1}})
        return lambda t: letras.get(t) or extra.get(t) or cambia(t)

    def prosa(self, t):
        if t and t not in self.textos:
            self.faltan.add(t)
        return self.textos.get(t, t)

    def pasa(self, x, donde="", clave=None):
        """Recorre el contenido y traduce cada parte según la clave en la que está."""
        cod = self.ajuste(donde)
        if isinstance(x, dict):
            donde = x.get("id") or donde
            r = {}
            for k, v in x.items():
                if k == "ej":
                    r[k] = [self.pasa(e, f"{donde}.{i}") for i, e in enumerate(v)]
                elif k == "ops":
                    r[k] = [[cod(o[0])] + [self.prosa(t) for t in o[1:]] for o in v]
                elif k == "fallos":
                    r[k] = {(cod(f.capitalize()) if f.capitalize() in self.codigo else cod(f)).lower(): self.prosa(t) for f, t in v.items()}
                elif k == "pasos" and v and isinstance(v[0], str):
                    r[k] = [self.prosa(t) for t in v]
                else:
                    r[k] = self.pasa(v, donde, k)
            return r
        if isinstance(x, (list, tuple)):
            return [self.pasa(v, donde, clave) for v in x]
        if isinstance(x, str) and clave in PROSA:
            return self.prosa(x)
        if isinstance(x, str) and clave in CODIGO:
            return cod(x)
        return x
