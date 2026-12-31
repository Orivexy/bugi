"""Ejecuta el código del alumno y cuenta qué ha pasado. Lo usan construir.py y la web (con Pyodide)."""
import builtins, contextlib, io, json, sys, traceback

GIROS = [(1, 0), (0, 1), (-1, 0), (0, -1)]          # este, sur, oeste, norte


class Choque(Exception):
    pass


class SinFin(BaseException):
    pass


class SinRespuesta(Exception):
    pass


def ver(x, prof=0):
    """Texto corto de un valor, con comillas dobles como en las lecciones."""
    if isinstance(x, str):
        t = json.dumps(x, ensure_ascii=False)
    elif prof > 3:
        t = "..."
    elif isinstance(x, list):
        t = "[" + ", ".join(ver(i, prof + 1) for i in x[:20]) + (", ..." if len(x) > 20 else "") + "]"
    elif isinstance(x, tuple):
        t = "(" + ", ".join(ver(i, prof + 1) for i in x) + ("," if len(x) == 1 else "") + ")"
    elif isinstance(x, dict):
        t = "{" + ", ".join(f"{ver(k, prof + 1)}: {ver(v, prof + 1)}" for k, v in list(x.items())[:20]) + "}"
    elif type(x).__module__ == "alumno":
        t = type(x).__name__ + "(" + ", ".join(f"{k}={ver(v, prof + 1)}" for k, v in vars(x).items()) + ")"
    else:
        t = str(x)
    return t if len(t) <= 120 else t[:117] + "..."


def es_dato(k, x):
    return not k.startswith("__") and not callable(x) and type(x).__name__ != "module"


def clasifica(e):
    """Qué bicho es cada error."""
    m = str(e)
    if isinstance(e, SinFin):
        return "bucle"
    if isinstance(e, RecursionError):
        return "espejo"
    if isinstance(e, Choque):
        return "piedra"
    if isinstance(e, IndentationError):
        return "sangria"
    if isinstance(e, SyntaxError):
        if "f-string" in m and "'}'" in m or "never closed" in m or "unmatched" in m or "does not match" in m:
            return "parentesis"
        if "unterminated" in m:
            return "comillas"
        if "expected ':'" in m:
            return "dospuntos"
        if "'=='" in m:
            return "igual"
        return "enredo"
    if isinstance(e, TypeError):
        return "argumentos" if "argument" in m and "bad" not in m and "int()" not in m else "tipos"
    for tipo, bicho in ((NameError, "nombre"), (ImportError, "nombre"), (IndexError, "indice"), (KeyError, "clave"),
                        (AttributeError, "atributo"), (ZeroDivisionError, "cero"), (ValueError, "valor")):
        if isinstance(e, tipo):
            return bicho
    return "enredo"


class Jardin:
    def __init__(self, mapa):
        self.mapa = mapa
        self.hojas, self.casa, self.dibujo, self.pintadas = set(), None, set(), set()
        for y, fila in enumerate(mapa):
            for x, c in enumerate(fila):
                if c == "*":
                    self.hojas.add((x, y))
                elif c == "C":
                    self.casa = (x, y)
                elif c == "o":
                    self.dibujo.add((x, y))
                elif c in ">v<^RDLU":
                    self.x, self.y, self.d = x, y, ">v<^RDLU".index(c) % 4
                    if c in "RDLU":
                        self.dibujo.add((x, y))
        self.hechos = []

    def delante(self):
        return self.x + GIROS[self.d][0], self.y + GIROS[self.d][1]

    def casilla(self, x, y):
        return self.mapa[y][x] if 0 <= y < len(self.mapa) and 0 <= x < len(self.mapa[y]) else "#"

    def es_libre(self, x, y):
        return self.casilla(x, y) not in "#~"

    def apunta(self, que):
        marco = sys._getframe(2)
        while marco.f_code.co_filename != "alumno":
            marco = marco.f_back
        self.hechos.append([marco.f_lineno - 1, self.x, self.y, self.d, que])

    def ordenes(self):
        def avanza():
            x, y = self.delante()
            if not self.es_libre(x, y):
                self.apunta("choca")
                raise Choque("charco" if self.casilla(x, y) == "~" else "choca")
            self.x, self.y = x, y
            self.apunta("anda")

        def salta():
            x, y = self.delante()
            dx, dy = GIROS[self.d]
            if self.casilla(x, y) == "#" or not self.es_libre(x + dx, y + dy):
                self.apunta("choca")
                raise Choque("salto")
            self.x, self.y = x + dx, y + dy
            self.apunta("salta")

        def pinta():
            self.pintadas.add((self.x, self.y))
            self.apunta("pinta")

        def lee():
            c = self.casilla(self.x, self.y)
            if not c.isdigit():
                self.apunta("nada")
                raise Choque("sin cartel")
            return int(c)

        def derecha():
            self.d = (self.d + 1) % 4
            self.apunta("gira")

        def izquierda():
            self.d = (self.d + 3) % 4
            self.apunta("gira")

        def come():
            if (self.x, self.y) not in self.hojas:
                self.apunta("nada")
                raise Choque("sin hoja")
            self.hojas.discard((self.x, self.y))
            self.apunta("come")

        return dict(avanza=avanza, derecha=derecha, izquierda=izquierda, come=come, salta=salta, pinta=pinta, lee=lee,
                    hay_cartel=lambda: self.casilla(self.x, self.y).isdigit(), hay_charco=lambda: self.casilla(*self.delante()) == "~",
                    libre=lambda: self.es_libre(*self.delante()), hay_hoja=lambda: (self.x, self.y) in self.hojas)

    def ganado(self):
        return not self.hojas and self.pintadas == self.dibujo and (self.casa is None or self.casa == (self.x, self.y))


def corre(codigo, resp=(), mapa=None, limite=5000, pasos=400, nombres=None):
    """salida: todo lo que se ve. impreso: solo los print. traza: [línea, variables después, salida después]."""
    sale, impreso, resp, traza, vueltas = io.StringIO(), [], [str(r) for r in resp], [], 0
    jardin = Jardin(mapa) if mapa else None

    def entrada(pregunta=""):
        if not resp:
            raise SinRespuesta(str(pregunta))
        r = resp.pop(0)
        sale.write(f"{pregunta}{r}\n")
        return r

    def muestra(*a, **k):
        b = io.StringIO()
        k.pop("file", None)
        print(*a, **k, file=b)
        impreso.append(b.getvalue())
        if sale.tell() < 20000:
            sale.write(b.getvalue())

    def foto(marco):
        v = {**marco.f_globals, **marco.f_locals}
        return {k: ver(x) for k, x in v.items() if es_dato(k, x)}

    def cierra(marco):
        if traza and traza[-1][1] is None:
            traza[-1][1:] = [foto(marco), sale.getvalue()]

    def mira(marco, evento, _):
        nonlocal vueltas
        if marco.f_code.co_filename != "alumno":
            return None
        # Python pasa dos veces por la línea de class: la segunda no aporta nada
        cuerpo_clase = not marco.f_code.co_flags & 1 and marco.f_code.co_name != "<module>"
        if evento == "line" and not (cuerpo_clase and marco.f_lineno == marco.f_code.co_firstlineno):
            vueltas += 1
            if vueltas > limite:
                raise SinFin()
            cierra(marco)
            if len(traza) < pasos:
                traza.append([marco.f_lineno - 1, None, None])
        elif evento == "return" and marco.f_code.co_name == "<module>":
            cierra(marco)
        return mira

    error = None
    entorno = {"__name__": "alumno", "__builtins__": {**vars(builtins), "input": entrada, "print": muestra}}
    if jardin:
        entorno.update({(nombres or {}).get(k, k): f for k, f in jardin.ordenes().items()})
    antes = sys.gettrace()
    try:
        programa = compile(codigo, "alumno", "exec")
        with contextlib.redirect_stdout(io.StringIO()):
            sys.settrace(mira)
            try:
                exec(programa, entorno)
            finally:
                sys.settrace(antes)
    except (Exception, SinFin, SystemExit) as e:
        if isinstance(e, SyntaxError):
            linea = (e.lineno or 1) - 1
        else:
            linea = next((t.lineno - 1 for t in reversed(traceback.extract_tb(e.__traceback__)) if t.filename == "alumno"), 0)
        if not isinstance(e, SystemExit):
            error = {"tipo": type(e).__name__, "linea": linea, "detalle": str(e),
                     "bicho": None if isinstance(e, SinRespuesta) else clasifica(e)}
    if traza and traza[-1][1] is None:
        traza.pop()
    return {"salida": sale.getvalue().rstrip("\n"), "impreso": "".join(impreso).rstrip("\n"), "error": error, "traza": traza,
            "jardin": {"hechos": jardin.hechos[:1500], "ganado": jardin.ganado(), "hojas": len(jardin.hojas),
                       "faltan": len(jardin.dibujo - jardin.pintadas), "sobran": len(jardin.pintadas - jardin.dibujo)} if jardin else None}
