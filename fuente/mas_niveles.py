"""Más jardín (30), más retos (24), proyectos (5 de 4 pasos) y «suelta el bicho» (16)."""
from niveles import J, R

# Mapa: además de lo de niveles.py · ~ charco · 1-9 cartel · o casilla por pintar · R D L U Bugi sobre una casilla por pintar
JARDIN = [
 {"nombre": "Charcos", "niveles": [
  J("Un salto", "Los charcos no se pisan. salta() pasa por encima y cae en la casilla de después.", [">~.C"],
    "salta()\navanza()", "Un salto te deja en la casilla que hay detrás del charco. Luego queda un paso."),
  J("De salto en salto", "Tres charcos seguidos.", [">~.~.~.C"],
    "for i in range(3):\n    salta()\navanza()", "Cada salto te deja justo delante del siguiente charco."),
  J("Merienda con charcos", "Salta, come y sigue. Tres veces.", [">~*.~*.~*C"],
    "for i in range(3):\n    salta()\n    come()\n    avanza()", "Busca las tres órdenes que se repiten."),
  J("¿Seco o mojado?", "hay_charco() te dice si tienes un charco delante. libre() dice que no cuando lo hay.", [">.~..~.~.C"],
    "while libre() or hay_charco():\n    if hay_charco():\n        salta()\n    else:\n        avanza()", "Sigue mientras esté libre o haya un charco. Dentro, decide si saltas o andas."),
  J("Día de lluvia", "Una vuelta al jardín, con hojas en las esquinas.", [">.~.*", ".....", "....~", ".....", "*.~.*"],
    "for i in range(3):\n    while libre() or hay_charco():\n        if hay_charco():\n            salta()\n        else:\n            avanza()\n    come()\n    derecha()", "Es el programa anterior dentro de un for de tres vueltas, y al final de cada lado comes y giras."),
  J("Pies mojados", "Este programa acaba en el agua. Arréglalo.", [">.~.~.C"],
    "avanza()\nfor i in range(2):\n    salta()\navanza()", "Después del primer salto ya estás delante del segundo charco: no hace falta avanzar.", "for i in range(3):\n    avanza()\n    salta()"),
 ]},
 {"nombre": "Carteles", "niveles": [
  J("El primer cartel", "lee() devuelve el número del cartel que pisas. Aquí dice cuántos pasos faltan.", [">4...C."],
    "avanza()\nn = lee()\nfor i in range(n):\n    avanza()", "Guarda lo que lees en n y úsalo en range(n)."),
  J("Baja lo que diga", "El cartel dice cuántos pasos hay que bajar.", [">.3.", "....", "....", "..C.", "...."],
    "avanza()\navanza()\nn = lee()\nderecha()\nfor i in range(n):\n    avanza()", "Lee antes de irte del cartel. Luego gira y baja."),
  J("Par o impar", "Si el cartel es par, a la derecha. Si es impar, a la izquierda.", [">.2##", "##.##", "##1.2", "####C"],
    "for i in range(3):\n    avanza()\n    while not hay_cartel():\n        avanza()\n    if lee() % 2 == 0:\n        derecha()\n    else:\n        izquierda()\navanza()", "hay_cartel() dice si estás encima de uno. Un número es par si al dividirlo entre 2 sobra 0."),
  J("La suma", "Suma todos los carteles y baja esos pasos.", [">2.1.2", "......", "......", "......", "......", ".....C", "......"],
    "t = 0\nwhile libre():\n    avanza()\n    if hay_cartel():\n        t = t + lee()\nderecha()\nfor i in range(t):\n    avanza()", "Empieza con t = 0 y súmale cada cartel que encuentres."),
  J("El mayor", "Baja tantos pasos como diga el cartel más alto.", [">3.5.1", "......", "......", "......", "......", ".....C", "......"],
    "m = 0\nwhile libre():\n    avanza()\n    if hay_cartel() and lee() > m:\n        m = lee()\nderecha()\nfor i in range(m):\n    avanza()", "Guarda en m el mayor visto hasta ahora y cámbialo solo si encuentras uno más alto."),
  J("De cartel en cartel", "Cada cartel dice a cuántos pasos está el siguiente.", [">2.3..1C."],
    "avanza()\nwhile hay_cartel():\n    for i in range(lee()):\n        avanza()", "Mientras estés en un cartel, avanza lo que diga."),
  J("Cuántos giros", "El cartel dice cuántas veces hay que girar a la derecha.", [">.1#", "##.#", "##31", "###C"],
    "for i in range(3):\n    avanza()\n    while not hay_cartel():\n        avanza()\n    for j in range(lee()):\n        derecha()\navanza()", "Tres giros a la derecha son uno a la izquierda."),
  J("Leer antes de tiempo", "Falla nada más empezar. ¿Por qué?", [">3..C."],
    "avanza()\nn = lee()\nfor i in range(n):\n    avanza()", "Mira dónde está Bugi cuando se ejecuta lee().", "n = lee()\navanza()\nfor i in range(n):\n    avanza()"),
 ]},
 {"nombre": "Pintar", "niveles": [
  J("Tres manchas", "pinta() pinta la casilla en la que estás. Pinta solo las marcadas.", [">ooo"],
    "for i in range(3):\n    avanza()\n    pinta()", "Avanza y pinta, tres veces."),
  J("A rayas", "Una sí y otra no.", [">o.o.o"],
    "for i in range(5):\n    avanza()\n    if i % 2 == 0:\n        pinta()", "i va de 0 a 4. Las casillas marcadas son las de i par."),
  J("El marco", "Pinta el borde. Bugi ya está encima de una casilla marcada.", ["Rooo", "o..o", "o..o", "oooo"],
    "for lado in range(4):\n    for i in range(3):\n        avanza()\n        pinta()\n    derecha()", "Cuatro lados de tres casillas. La última que pintas es la de salida."),
  J("La diagonal", "Solo la diagonal, sin manchar lo demás.", [">....", ".o...", "..o..", "...o.", "....o"],
    "for i in range(4):\n    avanza()\n    derecha()\n    avanza()\n    pinta()\n    izquierda()", "Es la escalera de antes, pintando al final de cada escalón."),
  J("Se pasa de largo", "Pinta una casilla de más. Arréglalo.", [">ooo."],
    "for i in range(3):\n    avanza()\n    pinta()", "Cuenta las casillas marcadas y mira el número de range.", "for i in range(4):\n    avanza()\n    pinta()"),
  J("Todo el muro", "Pinta las tres filas enteras.", ["Rooo", "oooo", "oooo"],
    "def fila():\n    pinta()\n    while libre():\n        avanza()\n        pinta()\nfila()\nderecha()\navanza()\nderecha()\nfila()\nizquierda()\navanza()\nizquierda()\nfila()", "Crea fila(): pinta donde estás y sigue pintando mientras puedas avanzar."),
  J("La cruz", "Empiezas en el centro. Los cuatro brazos son iguales.", ["..o..", "..o..", "ooRoo", "..o..", "..o.."],
    "pinta()\nfor brazo in range(4):\n    for i in range(2):\n        avanza()\n        pinta()\n    derecha()\n    derecha()\n    for i in range(2):\n        avanza()\n    izquierda()", "Un brazo es ir pintando, dar la vuelta y volver al centro. Repítelo cuatro veces, girando."),
  J("Gráfico de barras", "Cada cartel dice cuántas casillas pintar en su fila.", ["v....", "3ooo.", "1o...", "4oooo"],
    "for fila in range(3):\n    avanza()\n    n = lee()\n    izquierda()\n    for i in range(n):\n        avanza()\n        pinta()\n    derecha()\n    derecha()\n    for i in range(n):\n        avanza()\n    izquierda()", "Lee n, pinta n casillas, da la vuelta y vuelve al cartel."),
  J("El triángulo", "Cada fila tiene una casilla más que la anterior.", ["R...", "oo..", "ooo.", "oooo"],
    "for n in range(4):\n    pinta()\n    for i in range(n):\n        avanza()\n        pinta()\n    derecha()\n    derecha()\n    for i in range(n):\n        avanza()\n    izquierda()\n    if libre():\n        avanza()\n    izquierda()", "El for de fuera lleva n de 0 a 3, y cada fila avanza n veces."),
  J("El tablero de ajedrez", "Una casilla sí y otra no, en las tres filas.", ["R.o.o", ".o.o.", "o.o.o"],
    "n = 0\nfor giro in [derecha, izquierda, derecha]:\n    for i in range(5):\n        if n % 2 == 0:\n            pinta()\n        n = n + 1\n        if libre():\n            avanza()\n    giro()\n    if libre():\n        avanza()\n    giro()", "Recorre las filas en zigzag con un contador n, y pinta cuando n sea par."),
 ]},
 {"nombre": "Recordar", "niveles": [
  J("Una lista de órdenes", "Una lista también puede guardar órdenes, sin paréntesis. Al recorrerla, las llamas.", [">.#", "#.C"],
    "for orden in [avanza, derecha, avanza, izquierda, avanza]:\n    orden()", "for orden in [avanza, derecha, ...]: y dentro, orden()."),
  J("El mensaje", "Cada letra es una orden: A avanza, D gira a la derecha e I a la izquierda. El mensaje es AADAIA.", [">..#", "##.C"],
    'for letra in "AADAIA":\n    if letra == "A":\n        avanza()\n    elif letra == "D":\n        derecha()\n    else:\n        izquierda()', "Recorre el texto con un for y decide con if, elif y else."),
  J("Apúntalo", "Lee todos los carteles primero. Cada uno es un tramo del camino que viene después, girando antes a la derecha.", [">2.3.1", "..C...", "......", "......"],
    "pasos = []\nwhile libre():\n    avanza()\n    if hay_cartel():\n        pasos.append(lee())\nfor n in pasos:\n    derecha()\n    for i in range(n):\n        avanza()", "Guarda los números con append en una lista vacía y recórrela al llegar al final."),
  J("El diccionario de giros", "El 1 es girar a la derecha y el 2, a la izquierda. Guárdalo en un diccionario.", [">.1##", "##.##", "##2.1", "####.", "####C"],
    "giros = {1: derecha, 2: izquierda}\nfor i in range(3):\n    avanza()\n    while not hay_cartel():\n        avanza()\n    giros[lee()]()\nwhile libre():\n    avanza()", "giros[lee()] te da la orden. Con () detrás, se ejecuta."),
  J("Volver a casa", "Ve a por la hoja contando los pasos y vuelve hasta la flor.", ["C>....*"],
    "n = 0\nwhile not hay_hoja():\n    avanza()\n    n = n + 1\ncome()\nderecha()\nderecha()\nfor i in range(n + 1):\n    avanza()", "La flor está un paso más allá de donde empezaste."),
  J("Recordar sin contar", "Lo mismo, pero sin contador: una función que se llama a sí misma ya se acuerda.", ["C>.......*"],
    "def ve():\n    if hay_hoja():\n        come()\n        derecha()\n        derecha()\n    else:\n        avanza()\n        ve()\n        avanza()\nve()\navanza()", "Avanza antes de llamarte y avanza otra vez después: cada llamada pendiente es un paso de vuelta."),
 ]},
]

RETOS = [
 {"nombre": "Con textos", "retos": [
  R("t_inicial", "Las iniciales", "Crea iniciales(nombre): con Ana Ruiz devuelve AR.", 'def iniciales(nombre):\n    r = ""\n    for p in nombre.split():\n        r = r + p[0]\n    return r', None, "nombre.split() da una lista con las palabras.", "def iniciales(nombre):\n    ", ['print(iniciales("Ana Ruiz"))', 'print(iniciales("Juan Luis Sanz Gil"))']),
  R("t_larga", "La palabra más larga", "Crea larga(frase): devuelve la palabra con más letras. Si empatan, la primera.", 'def larga(frase):\n    mejor = ""\n    for p in frase.split():\n        if len(p) > len(mejor):\n            mejor = p\n    return mejor', None, "Guarda la mejor hasta ahora y compárala con cada palabra.", "def larga(frase):\n    ", ['print(larga("me gusta programar mucho"))', 'print(larga("sol mar"))']),
  R("t_censura", "Asteriscos", "Crea tapa(clave): devuelve el mismo número de asteriscos que letras tiene.", 'def tapa(clave):\n    return "*" * len(clave)', None, "Un texto se puede multiplicar por un número.", "def tapa(clave):\n    ", ['print(tapa("gato"))', 'print(tapa("a"))']),
  R("t_espacios", "Sin espacios", "Crea junta(texto): devuelve el texto sin ningún espacio.", 'def junta(texto):\n    return texto.replace(" ", "")', None, "replace puede cambiar una cosa por nada.", "def junta(texto):\n    ", ['print(junta("a b c"))', 'print(junta("hola que tal"))']),
  R("t_cesar", "Mensaje secreto", "Crea cifra(texto): cambia cada letra por la siguiente del abecedario. Con hal devuelve ibm. No habrá ninguna z.", 'def cifra(texto):\n    r = ""\n    for c in texto:\n        r = r + chr(ord(c) + 1)\n    return r', None, "ord da el número de una letra y chr hace lo contrario.", "def cifra(texto):\n    ", ['print(cifra("hal"))', 'print(cifra("abc"))']),
  R("t_repite", "Eco", "Crea eco(palabra): con sol devuelve sol sol sol.", 'def eco(palabra):\n    return " ".join([palabra] * 3)', None, "Únelas con un espacio en medio, pero sin dejar uno al final.", "def eco(palabra):\n    ", ['print("[" + eco("sol") + "]")', 'print("[" + eco("no") + "]")']),
  R("t_comprime", "Comprimir", "Crea comprime(texto): con aaabb devuelve a3b2.", 'def comprime(texto):\n    r = ""\n    n = 0\n    for i in range(len(texto)):\n        n = n + 1\n        if i == len(texto) - 1 or texto[i + 1] != texto[i]:\n            r = r + texto[i] + str(n)\n            n = 0\n    return r', None, "Cuenta mientras la letra siguiente sea igual. Cuando cambie, apunta la letra y el número.", "def comprime(texto):\n    ", ['print(comprime("aaabb"))', 'print(comprime("abc"))', 'print(comprime("aabaa"))']),
  R("t_anagrama", "Mismas letras", "Crea mismas(a, b): devuelve True si las dos palabras tienen las mismas letras, en cualquier orden.", "def mismas(a, b):\n    return sorted(a) == sorted(b)", None, "Ordena las letras de las dos y compara.", "def mismas(a, b):\n    ", ['print(mismas("roma", "amor"))', 'print(mismas("sol", "sal"))', 'print(mismas("aab", "abb"))']),
 ]},
 {"nombre": "Con listas y diccionarios", "retos": [
  R("d_pares", "Solo los pares", "Crea pares(lista): devuelve una lista con los números pares.", "def pares(lista):\n    r = []\n    for n in lista:\n        if n % 2 == 0:\n            r.append(n)\n    return r", None, "Un número es par si n % 2 da 0.", "def pares(lista):\n    ", ["print(pares([1, 2, 3, 4]))", "print(pares([7, 9]))"]),
  R("d_segundo", "El segundo mayor", "Crea segundo(lista): devuelve el segundo número más alto. No hay repetidos.", "def segundo(lista):\n    return sorted(lista)[-2]", None, "Si la ordenas, ¿en qué posición queda?", "def segundo(lista):\n    ", ["print(segundo([4, 9, 7]))", "print(segundo([1, 2]))"]),
  R("d_compra", "La cuenta de la compra", "Crea total(cesta, precios): suma lo que cuesta cada cosa de la cesta. precios es un diccionario.", "def total(cesta, precios):\n    t = 0\n    for c in cesta:\n        t = t + precios[c]\n    return t", None, "precios[cosa] te da lo que cuesta cada una.", "def total(cesta, precios):\n    ", ['print(total(["pan", "sal"], {"pan": 2, "sal": 1, "té": 4}))', 'print(total(["té", "té"], {"té": 4}))']),
  R("d_aprobados", "Quién aprueba", "Crea aprobados(notas): recibe un diccionario de nombres y notas, y devuelve la lista de quienes tienen 5 o más.", "def aprobados(notas):\n    r = []\n    for k, v in notas.items():\n        if v >= 5:\n            r.append(k)\n    return r", None, "Recorre el diccionario con items().", "def aprobados(notas):\n    ", ['print(aprobados({"Ana": 8, "Leo": 4, "Eva": 5}))', 'print(aprobados({"Leo": 2}))']),
  R("d_vuelta", "Darle la vuelta", "Crea invierte(d): cambia las claves por los valores.", "def invierte(d):\n    r = {}\n    for k, v in d.items():\n        r[v] = k\n    return r", None, "Crea otro diccionario y guarda r[valor] = clave.", "def invierte(d):\n    ", ['print(invierte({"uno": 1, "dos": 2}))', 'print(invierte({"a": "b"}))']),
  R("d_comunes", "En las dos", "Crea comunes(a, b): devuelve una lista con lo que está en las dos, en el orden de a.", "def comunes(a, b):\n    r = []\n    for x in a:\n        if x in b:\n            r.append(x)\n    return r", None, "Recorre a y mira con in si también está en b.", "def comunes(a, b):\n    ", ["print(comunes([1, 2, 3], [3, 1]))", "print(comunes([1], [2]))"]),
  R("d_tabla", "Sumar una tabla", "Crea suma(tabla): suma todos los números de una lista de listas.", "def suma(tabla):\n    t = 0\n    for fila in tabla:\n        t = t + sum(fila)\n    return t", None, "Suma cada fila y ve juntando los totales.", "def suma(tabla):\n    ", ["print(suma([[1, 2], [3, 4]]))", "print(suma([[5], [], [1]]))"]),
  R("d_grupos", "Hacer grupos", "Crea grupos(lista, n): la reparte en listas de n en n. La última puede ser más corta.", "def grupos(lista, n):\n    r = []\n    for i in range(0, len(lista), n):\n        r.append(lista[i:i + n])\n    return r", None, "range(0, len(lista), n) salta de n en n, y lista[i:i + n] coge un trozo.", "def grupos(lista, n):\n    ", ["print(grupos([1, 2, 3, 4, 5], 2))", "print(grupos([1, 2], 3))"]),
 ]},
 {"nombre": "Para valientes", "retos": [
  R("v_romanos", "Números romanos", "Crea romano(texto): pasa un número romano a normal. Con XIV devuelve 14.", 'def romano(texto):\n    v = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}\n    t = 0\n    for i in range(len(texto)):\n        n = v[texto[i]]\n        if i + 1 < len(texto) and v[texto[i + 1]] > n:\n            t = t - n\n        else:\n            t = t + n\n    return t', None, "Si una letra vale menos que la siguiente, resta. Si no, suma.", 'def romano(texto):\n    v = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}\n    ', ['print(romano("XIV"))', 'print(romano("III"))', 'print(romano("XC"))']),
  R("v_binario", "A binario", "Crea binario(n): devuelve el número en binario, como texto. Con 5 devuelve 101.", 'def binario(n):\n    if n == 0:\n        return "0"\n    r = ""\n    while n > 0:\n        r = str(n % 2) + r\n        n = n // 2\n    return r', None, "Divide entre 2 una y otra vez y ve poniendo los restos delante. Cuidado con el 0.", "def binario(n):\n    ", ["print(binario(5))", "print(binario(0))", "print(binario(8))"]),
  R("v_parentesis", "Paréntesis en orden", "Crea bien(texto): devuelve True si todos los paréntesis se cierran en orden.", 'def bien(texto):\n    n = 0\n    for c in texto:\n        if c == "(":\n            n = n + 1\n        elif c == ")":\n            n = n - 1\n        if n < 0:\n            return False\n    return n == 0', None, "Suma 1 al abrir y resta 1 al cerrar. Si baja de 0, está mal.", "def bien(texto):\n    ", ['print(bien("(a(b))"))', 'print(bien(")("))', 'print(bien("(()"))']),
  R("v_vuelto", "Dar el cambio", "Crea cambio(n): devuelve cuántas monedas de 5, 2 y 1 hacen falta, usando las menos posibles. Con 8 devuelve [1, 1, 1].", "def cambio(n):\n    r = []\n    for m in [5, 2, 1]:\n        r.append(n // m)\n        n = n % m\n    return r", None, "n // 5 son las monedas de 5, y n % 5 es lo que queda por repartir.", "def cambio(n):\n    ", ["print(cambio(8))", "print(cambio(4))", "print(cambio(15))"]),
  R("v_mcd", "Divisor común", "Crea mcd(a, b): devuelve el número más grande que divide a los dos sin que sobre nada.", "def mcd(a, b):\n    while b != 0:\n        a, b = b, a % b\n    return a", None, "Prueba desde el más pequeño de los dos hacia abajo.", "def mcd(a, b):\n    ", ["print(mcd(12, 18))", "print(mcd(7, 5))", "print(mcd(10, 5))"]),
  R("v_criba", "Todos los primos", "Crea primos(n): devuelve la lista de primos hasta n, con n incluido.", "def primos(n):\n    r = []\n    for x in range(2, n + 1):\n        if all(x % p != 0 for p in r):\n            r.append(x)\n    return r", None, "Un número es primo si no lo divide ninguno de los primos anteriores.", "def primos(n):\n    ", ["print(primos(10))", "print(primos(2))", "print(primos(1))"]),
  R("v_aplana", "Lista plana", "Crea plana(lista): saca lo que haya dentro de otras listas, por muchas que sean. Con [1, [2, [3]]] devuelve [1, 2, 3].", "def plana(lista):\n    r = []\n    for x in lista:\n        if isinstance(x, list):\n            r = r + plana(x)\n        else:\n            r.append(x)\n    return r", None, "isinstance(x, list) dice si x es una lista. Si lo es, llámate otra vez.", "def plana(lista):\n    ", ["print(plana([1, [2, [3]]]))", "print(plana([[], [4]]))"]),
  R("v_vida", "El juego de la vida", "Crea vecinas(t, f, c): cuenta cuántas de las 8 casillas de alrededor valen 1. No te salgas de la tabla.", "def vecinas(t, f, c):\n    n = 0\n    for y in range(f - 1, f + 2):\n        for x in range(c - 1, c + 2):\n            if (y, x) != (f, c) and 0 <= y < len(t) and 0 <= x < len(t[y]):\n                n = n + t[y][x]\n    return n", None, "Dos for alrededor de la casilla. Sáltate la del centro y las que queden fuera.", "def vecinas(t, f, c):\n    ", ["print(vecinas([[1, 1, 0], [0, 1, 0], [0, 0, 1]], 1, 1))", "print(vecinas([[1, 1], [1, 1]], 0, 0))"]),
 ]},
]


def P(id, nombre, que, *pasos):
    """Cada paso: (título, qué pide, solución completa hasta ahí, pista, pruebas de input o código detrás)."""
    r, antes = [], ""
    for i, (titulo, pide, sol, pista, pruebas) in enumerate(pasos):
        con_tras = pruebas and isinstance(pruebas[0], str)
        r.append(R(f"{id}_{i + 1}", titulo, pide, sol, None if con_tras else pruebas, pista, antes, pruebas if con_tras else None))
        antes = sol.strip("\n")
    return {"id": id, "nombre": nombre, "que": que, "pasos": r}


PROYECTOS = [
 P("p_chat", "Un robot que contesta", "Un chat con el que puedes hablar",
  ("Que pregunte", "Pregunta con input y contesta: Has dicho hola (o lo que hayan escrito).", 't = input("Tú: ")\nprint("Has dicho " + t)', "Guarda la respuesta en una variable y únela con +.", [["hola"], ["qué tal"]]),
  ("Que no se calle", "Repite hasta que escriban adiós. Entonces muestra Hasta luego y termina.", 't = input("Tú: ")\nwhile t != "adiós":\n    print("Has dicho " + t)\n    t = input("Tú: ")\nprint("Hasta luego")', "Un while que sigue mientras t no sea adiós. Vuelve a preguntar dentro.", [["hola", "adiós"], ["adiós"]]),
  ("Que sepa cosas", "Crea un diccionario sabe con dos respuestas: hola → Muy buenas, nombre → Me llamo Robi. Si no conoce la palabra, muestra No te entiendo.", 'sabe = {"hola": "Muy buenas", "nombre": "Me llamo Robi"}\nt = input("Tú: ")\nwhile t != "adiós":\n    if t in sabe:\n        print(sabe[t])\n    else:\n        print("No te entiendo")\n    t = input("Tú: ")\nprint("Hasta luego")', "Mira con in si la palabra está en el diccionario antes de pedirla.", [["hola", "nombre", "adiós"], ["pizza", "adiós"]]),
  ("Que aprenda", "Si no conoce la palabra, pregunta la respuesta con otro input, guárdala y muestra Aprendido.", 'sabe = {"hola": "Muy buenas", "nombre": "Me llamo Robi"}\nt = input("Tú: ")\nwhile t != "adiós":\n    if t in sabe:\n        print(sabe[t])\n    else:\n        sabe[t] = input("¿Qué respondo? ")\n        print("Aprendido")\n    t = input("Tú: ")\nprint("Hasta luego")', "sabe[t] = input(...) guarda la respuesta nueva.", [["pizza", "Con piña no", "pizza", "adiós"], ["hola", "adiós"]])),
 P("p_cajero", "El cajero", "Un cajero automático con su menú",
  ("Dar dinero", "Crea saca(saldo, n): devuelve el saldo que queda.", "def saca(saldo, n):\n    return saldo - n", "Devuelve la resta con return.", ["print(saca(100, 30))", "print(saca(50, 50))"]),
  ("Sin números rojos", "Si no hay bastante, saca devuelve el saldo sin tocarlo.", "def saca(saldo, n):\n    if n > saldo:\n        return saldo\n    return saldo - n", "Comprueba antes si n es mayor que el saldo.", ["print(saca(100, 30))", "print(saca(20, 50))"]),
  ("El menú", "Debajo de la función: empieza con saldo 100 y pregunta una orden. Con saldo, muéstralo; con sacar, pregunta cuánto. Repite hasta salir.", 'def saca(saldo, n):\n    if n > saldo:\n        return saldo\n    return saldo - n\nsaldo = 100\norden = input("Orden: ")\nwhile orden != "salir":\n    if orden == "saldo":\n        print(saldo)\n    elif orden == "sacar":\n        saldo = saca(saldo, int(input("Cuánto: ")))\n    orden = input("Orden: ")', "Un while con if y elif dentro. Guarda lo que devuelve saca en saldo.", [["saldo", "salir"], ["sacar", "30", "saldo", "salir"]]),
  ("A prueba de despistes", "Si en vez de una cantidad escriben letras, muestra Cantidad no válida y sigue.", 'def saca(saldo, n):\n    if n > saldo:\n        return saldo\n    return saldo - n\nsaldo = 100\norden = input("Orden: ")\nwhile orden != "salir":\n    if orden == "saldo":\n        print(saldo)\n    elif orden == "sacar":\n        try:\n            saldo = saca(saldo, int(input("Cuánto: ")))\n        except ValueError:\n            print("Cantidad no válida")\n    orden = input("Orden: ")', "Mete la línea del int dentro de un try y recoge ValueError.", [["sacar", "mucho", "saldo", "salir"], ["sacar", "10", "saldo", "salir"]])),
 P("p_ahorcado", "El ahorcado", "El juego de adivinar la palabra",
  ("Tapar la palabra", "Crea tapada(palabra, dichas): muestra las letras que están en dichas y un - en las demás.", 'def tapada(palabra, dichas):\n    r = ""\n    for c in palabra:\n        if c in dichas:\n            r = r + c\n        else:\n            r = r + "-"\n    return r', "Recorre la palabra y ve formando otro texto.", ['print(tapada("gato", ["a"]))', 'print(tapada("oso", ["o", "s"]))']),
  ("Pedir letras", "Debajo: la palabra es gato. Pide letras y muestra la palabra tapada después de cada una, hasta que no quede ningún -.", 'def tapada(palabra, dichas):\n    r = ""\n    for c in palabra:\n        if c in dichas:\n            r = r + c\n        else:\n            r = r + "-"\n    return r\npalabra = "gato"\ndichas = []\nwhile "-" in tapada(palabra, dichas):\n    dichas.append(input("Letra: "))\n    print(tapada(palabra, dichas))', 'Mientras "-" siga en el resultado, pide una letra y añádela a la lista.', [["g", "a", "t", "o"], ["x", "o", "a", "g", "t"]]),
  ("Contar vidas", "Hay 3 vidas. Con cada letra que no está, quita una y muestra Vidas: 2 (o las que queden) antes de la palabra. Sin vidas, el juego acaba.", 'def tapada(palabra, dichas):\n    r = ""\n    for c in palabra:\n        if c in dichas:\n            r = r + c\n        else:\n            r = r + "-"\n    return r\npalabra = "gato"\ndichas = []\nvidas = 3\nwhile "-" in tapada(palabra, dichas) and vidas > 0:\n    letra = input("Letra: ")\n    dichas.append(letra)\n    if letra not in palabra:\n        vidas = vidas - 1\n        print(f"Vidas: {vidas}")\n    print(tapada(palabra, dichas))', "Añade vidas > 0 a la condición del while y resta con un if letra not in palabra.", [["x", "g", "a", "t", "o"], ["x", "y", "z"]]),
  ("El final", "Al terminar, muestra Has ganado o Era gato.", 'def tapada(palabra, dichas):\n    r = ""\n    for c in palabra:\n        if c in dichas:\n            r = r + c\n        else:\n            r = r + "-"\n    return r\npalabra = "gato"\ndichas = []\nvidas = 3\nwhile "-" in tapada(palabra, dichas) and vidas > 0:\n    letra = input("Letra: ")\n    dichas.append(letra)\n    if letra not in palabra:\n        vidas = vidas - 1\n        print(f"Vidas: {vidas}")\n    print(tapada(palabra, dichas))\nif vidas > 0:\n    print("Has ganado")\nelse:\n    print("Era " + palabra)', "Un if fuera del while: si quedan vidas, ha ganado.", [["g", "a", "t", "o"], ["x", "y", "z"]])),
 P("p_ppt", "Piedra, papel o tijera", "Una partida contra el ordenador",
  ("Quién gana", "Crea gana(a, b): devuelve True si a gana a b. Piedra gana a tijera, tijera a papel y papel a piedra.", 'def gana(a, b):\n    vence = {"piedra": "tijera", "tijera": "papel", "papel": "piedra"}\n    return vence[a] == b', "Un diccionario puede decir a quién vence cada uno.", ['print(gana("piedra", "tijera"))', 'print(gana("papel", "tijera"))', 'print(gana("papel", "papel"))']),
  ("El resultado", "Crea ronda(a, b): devuelve Ganas, Pierdes o Empate. Usa gana.", 'def gana(a, b):\n    vence = {"piedra": "tijera", "tijera": "papel", "papel": "piedra"}\n    return vence[a] == b\ndef ronda(a, b):\n    if a == b:\n        return "Empate"\n    if gana(a, b):\n        return "Ganas"\n    return "Pierdes"', "Mira primero si son iguales.", ['print(ronda("papel", "papel"))', 'print(ronda("papel", "piedra"))', 'print(ronda("papel", "tijera"))']),
  ("Tres rondas", "El ordenador saca piedra, papel y tijera, en ese orden. En cada ronda pregunta la jugada y muestra el resultado.", 'def gana(a, b):\n    vence = {"piedra": "tijera", "tijera": "papel", "papel": "piedra"}\n    return vence[a] == b\ndef ronda(a, b):\n    if a == b:\n        return "Empate"\n    if gana(a, b):\n        return "Ganas"\n    return "Pierdes"\nfor rival in ["piedra", "papel", "tijera"]:\n    print(ronda(input("Tu jugada: "), rival))', "Recorre la lista de jugadas del ordenador con un for.", [["papel", "papel", "papel"], ["piedra", "tijera", "piedra"]]),
  ("El marcador", "Cuenta las que ganas y, al final, muestra Has ganado 2 (o las que sean).", 'def gana(a, b):\n    vence = {"piedra": "tijera", "tijera": "papel", "papel": "piedra"}\n    return vence[a] == b\ndef ronda(a, b):\n    if a == b:\n        return "Empate"\n    if gana(a, b):\n        return "Ganas"\n    return "Pierdes"\npuntos = 0\nfor rival in ["piedra", "papel", "tijera"]:\n    r = ronda(input("Tu jugada: "), rival)\n    print(r)\n    if r == "Ganas":\n        puntos = puntos + 1\nprint(f"Has ganado {puntos}")', "Un contador que empieza en 0 y sube solo cuando el resultado es Ganas.", [["papel", "tijera", "piedra"], ["papel", "papel", "papel"]])),
 P("p_tareas", "Lista de tareas", "Apuntar, tachar y ver lo que queda",
  ("El molde", "Crea la clase Tarea. Recibe un texto y empieza con hecha en False.", "class Tarea:\n    def __init__(self, texto):\n        self.texto = texto\n        self.hecha = False", "En __init__ guarda los dos datos en self.", ['t = Tarea("Leer")\nprint(t.texto, t.hecha)']),
  ("Mostrarla", "Añade ver(): devuelve [ ] Leer si está pendiente y [x] Leer si está hecha.", 'class Tarea:\n    def __init__(self, texto):\n        self.texto = texto\n        self.hecha = False\n    def ver(self):\n        if self.hecha:\n            return "[x] " + self.texto\n        return "[ ] " + self.texto', "Un if con self.hecha y dos return.", ['t = Tarea("Leer")\nprint(t.ver())\nt.hecha = True\nprint(t.ver())']),
  ("La lista", "Crea la clase Lista, con tareas vacía y pon(texto), que añade una Tarea nueva.", 'class Tarea:\n    def __init__(self, texto):\n        self.texto = texto\n        self.hecha = False\n    def ver(self):\n        if self.hecha:\n            return "[x] " + self.texto\n        return "[ ] " + self.texto\nclass Lista:\n    def __init__(self):\n        self.tareas = []\n    def pon(self, texto):\n        self.tareas.append(Tarea(texto))', "self.tareas es una lista, y pon le añade Tarea(texto) con append.", ['l = Lista()\nl.pon("Leer")\nl.pon("Dormir")\nfor t in l.tareas:\n    print(t.ver())']),
  ("Tachar y contar", "Añade a Lista: tacha(i), que marca como hecha la tarea i, y quedan(), que devuelve cuántas faltan.", 'class Tarea:\n    def __init__(self, texto):\n        self.texto = texto\n        self.hecha = False\n    def ver(self):\n        if self.hecha:\n            return "[x] " + self.texto\n        return "[ ] " + self.texto\nclass Lista:\n    def __init__(self):\n        self.tareas = []\n    def pon(self, texto):\n        self.tareas.append(Tarea(texto))\n    def tacha(self, i):\n        self.tareas[i].hecha = True\n    def quedan(self):\n        n = 0\n        for t in self.tareas:\n            if not t.hecha:\n                n = n + 1\n        return n', "tacha cambia self.tareas[i].hecha. quedan recorre la lista y cuenta.", ['l = Lista()\nl.pon("Leer")\nl.pon("Dormir")\nl.tacha(0)\nprint(l.quedan())\nprint(l.tareas[0].ver())'])),
]

# Suelta el bicho: el programa funciona, y con UN carácter distinto aparece ese error. (bicho, programa, una solución)
SUELTA = [dict(id=i, cod=c, solucion=s) for i, c, s in [
 ("dospuntos", 'n = 4\nif n > 2:\n    print("Sí")', 'n = 4\nif n > 2\n    print("Sí")'),
 ("comillas", 'print("Hola")\nprint("Adiós")', 'print("Hola)\nprint("Adiós")'),
 ("parentesis", "print(max(3, 8))", "print(max(3, 8)"),
 ("igual", 'n = 4\nif n == 4:\n    print("Cuatro")', 'n = 4\nif n = 4:\n    print("Cuatro")'),
 ("nombre", "nota = 7\nprint(nota)", "nota = 7\nprint(nta)"),
 ("cero", "total = 10\nprint(total / 5)", "total = 10\nprint(total / 0)"),
 ("indice", "n = [5, 6, 7]\nprint(n[2])", "n = [5, 6, 7]\nprint(n[3])"),
 ("sangria", "for i in range(3):\n    print(i)", " for i in range(3):\n    print(i)"),
 ("enredo", "mi_edad = 15\nprint(mi_edad)", "mi edad = 15\nprint(mi_edad)"),
 ("tipos", 'print("4" + "2")', 'print("4" - "2")'),
 ("argumentos", "def doble(n):\n    return n * 2\nprint(doble(4))", "def doble(n):\n    return n * 2\nprint(doble())"),
 ("clave", 'd = {"a": 1, "b": 2}\nprint(d["a"])', 'd = {"a": 1, "b": 2}\nprint(d["c"])'),
 ("valor", 'print(int("25") + 1)', 'print(int("2x") + 1)'),
 ("atributo", 't = "hola"\nprint(t.upper())', 't = "hola"\nprint(t.uper())'),
 ("bucle", "n = 3\nwhile n > 0:\n    print(n)\n    n = n - 1", "n = 3\nwhile n > 0:\n    print(n)\n    n = n + 1"),
 ("espejo", 'def baja(n):\n    if n == 0:\n        return "Ya"\n    return baja(n - 1)\nprint(baja(3))', 'def baja(n):\n    if n == 0:\n        return "Ya"\n    return baja(n - 0)\nprint(baja(3))'),
]]
