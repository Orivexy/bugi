# Contenido del curso. construir.py lo ejecuta en Python real antes de generar index.html.
#
# demo: explicación paso a paso. cod = líneas; pasos = un texto por cada línea que se ejecuta;
#       antes = ejercicio delante del que aparece; resp = lo que se teclea en cada input.
# elige / hueco: ops = [texto, explicación del fallo]; la primera es la correcta.
# escribe: bien = respuesta; fallos = explicación por respuesta típica.
# caza: bien = índice de la línea con el bug; arreglo = línea corregida.
# ordena: lineas en su orden correcto.
# ultima: solo cuenta la última línea que sale. libre: la pregunta no es sobre la salida.

UNIDADES = [
 {"nombre": "Primeros pasos", "escena": "dia", "lecciones": [
  {"id": "print", "icono": '" "', "nombre": "Mostrar texto", "tema": "print y comillas",
   "idea": "print muestra algo. Con comillas es texto; sin comillas, Python hace la cuenta.",
   "demos": [
    {"antes": 0, "cod": ['print("Hola")', 'print("Soy Bugi")'], "pasos": [
      "print es una orden: muestra en pantalla lo que va entre los paréntesis.",
      "Luego sigue con la línea de abajo. Python va siempre de arriba abajo, una línea cada vez."]},
    {"antes": 3, "cod": ['print("2 + 2")', "print(2 + 2)"], "pasos": [
      "Con comillas es texto, y sale tal cual.",
      "Sin comillas son números: Python hace la cuenta y muestra el resultado."]}],
   "ej": [
    {"t": "elige", "q": "¿Qué sale en pantalla?", "cod": 'print("Hola")', "si": "print muestra lo que hay entre los paréntesis.",
     "ops": [["Hola"], ['"Hola"', "Las comillas marcan dónde empieza y acaba el texto, pero no se muestran."], ['print("Hola")', "Eso es la orden. En pantalla solo sale lo que hay dentro."]]},
    {"t": "hueco", "q": "Haz que el programa salude", "cod": '___("Buenas")', "si": "print es la orden para mostrar algo.",
     "ops": [["print"], ["escribe", "Python solo entiende sus propias palabras, y están en inglés: aquí toca print."], ["Print", "Python distingue mayúsculas de minúsculas: print va todo en minúscula."]]},
    {"t": "caza", "q": "Hay un bug. Toca la línea que falla", "lin": ['print("Uno")', 'print("Dos)', 'print("Tres")'], "bien": 1, "arreglo": 'print("Dos")', "si": "Faltaban las comillas de cierre.", "no": "Fíjate en las comillas: siempre van de dos en dos. En la línea 2 falta la de cierre."},
    {"t": "escribe", "q": "Escribe lo que sale en pantalla", "cod": 'print("3 + 2")', "bien": "3 + 2", "si": "Entre comillas todo es texto, así que no hace la cuenta.", "fallos": {"5": "Entre comillas todo es texto: Python lo copia tal cual, sin hacer la cuenta."}, "no": "Entre comillas todo es texto, y sale tal cual: 3 + 2"},
    {"t": "ordena", "q": "Ordena el programa para que salga esto", "sale": "Preparados\nListos\nYa", "lineas": ['print("Preparados")', 'print("Listos")', 'print("Ya")'], "si": "Python lee de arriba abajo, línea a línea.", "no": "Python lee de arriba abajo: la primera línea es lo primero que sale."},
    {"t": "elige", "q": "Ahora sin comillas. ¿Qué sale?", "cod": "print(3 + 2)", "si": "Sin comillas son números, y Python hace la cuenta.",
     "ops": [["5"], ["3 + 2", "Eso saldría con comillas. Sin ellas son números y Python hace la cuenta."], ["Un error", "No falla: Python sabe sumar números dentro de print."]]}]},

  {"id": "variables", "icono": "x =", "nombre": "Guardar datos", "tema": "variables",
   "idea": "Una variable es una caja con nombre. Con = guardas algo dentro.",
   "demos": [
    {"antes": 0, "cod": ['nombre = "Ana"', "print(nombre)", 'nombre = "Leo"', "print(nombre)"], "pasos": [
      "Crea una caja llamada nombre y guarda Ana dentro. Eso es una variable.",
      "Sin comillas, print busca la caja y muestra lo que hay dentro.",
      "Si guardas otra cosa, cambia lo que hay en la caja. Ana desaparece.",
      "La misma orden ahora muestra Leo."]}],
   "ej": [
    {"t": "elige", "q": "¿Qué sale en pantalla?", "cod": 'nombre = "Ana"\nprint(nombre)', "si": "nombre es una caja, y print enseña lo que hay dentro.",
     "ops": [["Ana"], ["nombre", "Sin comillas, nombre es la variable: Python muestra lo que guarda, Ana."], ['"Ana"', "El valor es Ana. Las comillas no se muestran."]]},
    {"t": "hueco", "q": "Guarda el número 17 en edad", "cod": "edad ___ 17", "si": "Un solo = guarda el valor en la variable.", "libre": True,
     "ops": [["="], ["==", "Con dos == preguntas si son iguales. Para guardar se usa uno solo."], [":", "Los dos puntos no guardan nada. Para guardar se usa ="]]},
    {"t": "caza", "q": "Hay un bug. Toca la línea que falla", "lin": ["edad = 16", 'mi nombre = "Leo"', "print(edad)"], "bien": 1, "arreglo": 'mi_nombre = "Leo"', "si": "Los nombres de variable no llevan espacios.", "no": "Los nombres de variable no pueden llevar espacios. Falla la línea 2: sería mi_nombre."},
    {"t": "escribe", "q": "Escribe lo que sale en pantalla", "cod": "puntos = 10\npuntos = 25\nprint(puntos)", "bien": "25", "si": "El segundo valor sustituye al primero.", "fallos": {"10": "La segunda línea cambia el valor: 25 sustituye a 10.", "35": "No se suman: el segundo valor sustituye al primero, así que queda 25."}, "no": "puntos se queda con el último valor que le das: 25."},
    {"t": "ordena", "q": "Ordena el programa para que salga esto", "sale": "Hola Nora", "lineas": ['nombre = "Nora"', 'saludo = "Hola " + nombre', "print(saludo)"], "si": "Primero creas cada dato y luego lo usas.", "no": "No puedes usar una variable antes de crearla: primero nombre, luego saludo y al final print."},
    {"t": "elige", "q": "Cuidado con las comillas. ¿Qué sale?", "cod": 'x = 5\nprint("x")', "si": '"x" entre comillas es la letra, no la variable.',
     "ops": [["x"], ["5", "Saldría 5 con print(x). Entre comillas es solo la letra x."], ["Un error", "No falla: es un texto normal de una sola letra."]]}]},

  {"id": "numeros", "icono": "+1", "nombre": "Números y textos", "tema": "cuentas, int y str",
   "idea": "Los textos se pegan con + y los números se suman. int y str pasan de uno a otro.",
   "demos": [
    {"antes": 0, "cod": ["total = 2 + 3 * 4", "print(total)", "print(7 / 2)", "print(7 // 2)"], "pasos": [
      "Como en mates: primero multiplica 3 * 4 y luego suma 2. Guarda 14.",
      "Muestra lo que hay en total.",
      "Una barra divide. En Python los decimales van con punto.",
      "Dos barras dividen y se quedan solo con la parte entera."]},
    {"antes": 2, "cod": ['edad = "17"', "numero = int(edad)", "print(numero + 1)", 'print("Tengo " + str(numero))'], "pasos": [
      "Lleva comillas, así que es un texto, aunque parezca un número.",
      "int lo convierte en número. Mira la caja nueva: ya no tiene comillas.",
      "Con un número sí se puede sumar.",
      "str hace lo contrario: convierte el número en texto para poder pegarlo con otro."]}],
   "ej": [
    {"t": "elige", "q": "¿Qué sale en pantalla?", "cod": "print(1 + 2 * 5)", "si": "Primero se multiplica y luego se suma, como en mates.",
     "ops": [["11"], ["15", "Saldría 15 con (1 + 2) * 5. Sin paréntesis, primero se multiplica."], ["10", "2 * 5 son 10, y falta sumar 1."]]},
    {"t": "elige", "q": "¿Y si los números van entre comillas?", "cod": 'print("2" + "2")', "si": "Con textos, + los pega uno detrás de otro.",
     "ops": [["22"], ["4", "Entre comillas son textos, no números: + los pega y sale 22."], ["Un error", "No falla: se pueden pegar dos textos con +."]]},
    {"t": "hueco", "q": "Convierte el texto en número para que salga 18", "cod": 'edad = ___("17")\nprint(edad + 1)', "sale": "18", "si": "int convierte un texto en número entero.",
     "ops": [["int"], ["str", "str convierte a texto, y ya era texto. Para sumar necesitas int."], ["num", "num no existe en Python. El entero se llama int."]]},
    {"t": "caza", "q": "Hay un bug. Toca la línea que falla", "lin": ["edad = 17", 'texto = "Tengo " + edad', "print(texto)"], "bien": 1, "arreglo": 'texto = "Tengo " + str(edad)', "si": "No se puede pegar un texto y un número: antes hay que usar str(edad).", "no": "Falla la línea 2: mezcla un texto y un número. Hay que escribir str(edad)."},
    {"t": "escribe", "q": "Fíjate en las dos barras. ¿Qué sale?", "cod": "print(9 // 2)", "bien": "4", "si": "9 entre 2 da 4.5, y // quita los decimales.", "fallos": {"4.5": "Eso sale con una sola barra. Con // se quitan los decimales: 4.", "4,5": "Eso sale con una sola barra. Con // se quitan los decimales: 4.", "5": "// no redondea hacia arriba: quita los decimales y queda 4."}, "no": "9 entre 2 da 4.5. Sin los decimales queda 4."},
    {"t": "ordena", "q": "Ordena el programa para que salga esto", "sale": "18", "lineas": ['edad = "17"', "edad = int(edad)", "edad = edad + 1", "print(edad)"], "si": "Primero conviertes y después sumas.", "no": "Hay que convertir el texto en número antes de sumarle 1."}]},

  {"id": "input", "icono": "¿?", "nombre": "Preguntar", "tema": "input",
   "idea": "input pregunta y te da la respuesta, siempre como texto. Para hacer cuentas, usa int.",
   "demos": [
    {"antes": 0, "resp": ["Nora"], "cod": ['nombre = input("¿Tu nombre? ")', 'print("Hola " + nombre)'], "pasos": [
      "input hace una pregunta y espera. Alguien ha escrito Nora, y se guarda en la caja.",
      "Ahora el programa puede usar la respuesta."]},
    {"antes": 2, "resp": ["17"], "cod": ['edad = input("¿Edad? ")', "edad = int(edad)", "print(edad + 1)"], "pasos": [
      "Ojo: input siempre da texto, aunque escribas un número. Mira las comillas de la caja.",
      "int lo convierte en número, y las comillas desaparecen.",
      "Ahora sí se puede sumar."]}],
   "ej": [
    {"t": "elige", "q": "Alguien escribe Leo. ¿Qué sale al final?", "cod": 'nombre = input("¿Nombre? ")\nprint("Hola " + nombre)', "resp": ["Leo"], "ultima": True, "si": "La respuesta se guarda en nombre y luego se usa.",
     "ops": [["Hola Leo"], ["Hola nombre", "nombre va sin comillas: es la variable, y dentro está Leo."], ["¿Nombre?", "Esa es la pregunta, que sale antes. Al final sale el saludo."]]},
    {"t": "hueco", "q": "Pregunta la ciudad y guarda la respuesta", "cod": 'ciudad = ___("¿Dónde vives? ")', "resp": ["Vic"], "si": "input pregunta y espera la respuesta.",
     "ops": [["input"], ["print", "print muestra la pregunta, pero no espera a que nadie responda."], ["ask", "ask no existe en Python. Para preguntar se usa input."]]},
    {"t": "caza", "q": "Alguien escribe 17 y el programa falla. Toca la línea", "lin": ['edad = input("¿Edad? ")', "despues = edad + 1", "print(despues)"], "resp": ["17"], "bien": 1, "arreglo": "despues = int(edad) + 1", "si": "input da texto: antes de sumar hay que usar int.", "no": "Falla la línea 2: input da un texto, y a un texto no se le puede sumar 1. Falta int(edad)."},
    {"t": "escribe", "q": "Alguien escribe 5. ¿Qué sale al final?", "cod": 'n = input("Número: ")\nprint(n + n)', "resp": ["5"], "ultima": True, "bien": "55", "si": "input da texto, y + pega los textos.", "fallos": {"10": "Saldría 10 si usaras int. input da texto, y + pega los textos: 55."}, "no": "input da el texto 5. Al pegarlo consigo mismo sale 55."},
    {"t": "elige", "q": "Alguien escribe 8. ¿Qué se guarda en n?", "cod": 'n = input("Número: ")', "libre": True, "palabras": True, "si": "Siempre texto, escribas lo que escribas.",
     "ops": [["El texto 8"], ["El número 8", "input siempre da texto. Sería número si pusieras int(input(...))."], ["La pregunta", "La pregunta solo se muestra. Se guarda lo que alguien responde."]]},
    {"t": "ordena", "q": "Alguien escribe 17. Ordena el programa para que acabe en 18", "sale": "18", "resp": ["17"], "ultima": True, "lineas": ['edad = input("¿Edad? ")', "edad = int(edad)", "edad = edad + 1", "print(edad)"], "si": "Preguntas, conviertes, sumas y muestras.", "no": "Primero preguntas, luego conviertes con int, después sumas y al final muestras."}]},
 ]},

 {"nombre": "Decidir y repetir", "escena": "charco", "lecciones": [
  {"id": "if", "icono": "if", "nombre": "Tomar decisiones", "tema": "if y else",
   "idea": "if ejecuta su bloque solo si la condición se cumple. Si no, va por el else.",
   "demos": [
    {"antes": 0, "cod": ["nota = 7", "if nota >= 5:", '    print("Aprobado")', 'print("Fin")'], "pasos": [
      "Guarda 7 en nota.",
      "Se hace una pregunta: ¿7 es mayor o igual que 5? Sí, así que entra.",
      "Esta línea está más a la derecha: pertenece al if. A ese espacio se le llama sangría.",
      "Esta no tiene sangría. No depende del if y sale siempre."]},
    {"antes": 2, "cod": ["nota = 3", "if nota >= 5:", '    print("Aprobado")', "else:", '    print("A repasar")'], "pasos": [
      "Esta vez la nota es 3.",
      "¿3 es mayor o igual que 5? No. Se salta el bloque y busca el else.",
      "else significa «si no»: se ejecuta cuando la condición no se cumple."]}],
   "ej": [
    {"t": "elige", "q": "¿Qué sale en pantalla?", "cod": 'nota = 9\nif nota >= 5:\n    print("Aprobado")', "si": "9 es mayor que 5, así que entra en el if.",
     "ops": [["Aprobado"], ["Nada", "La condición se cumple, 9 >= 5, así que sí ejecuta el print."], ["True", "La condición vale True, pero no se muestra. Solo muestra algo el print."]]},
    {"t": "caza", "q": "Hay un bug. Toca la línea que falla", "lin": ["nota = 8", "if nota >= 5", '    print("Aprobado")'], "bien": 1, "arreglo": "if nota >= 5:", "si": "La línea del if siempre acaba en dos puntos.", "no": "Falla la línea 2: un if siempre acaba en dos puntos."},
    {"t": "hueco", "q": "Comprueba si edad es igual a 18", "cod": 'edad = 18\nif edad ___ 18:\n    print("Exacto")', "sale": "Exacto", "si": "== pregunta si dos valores son iguales.",
     "ops": [["=="], ["=", "Un solo = guarda un valor. Para comparar hacen falta dos."], ["=>", "Ese símbolo no existe en Python. Igual se escribe =="]]},
    {"t": "escribe", "q": "Escribe lo que sale en pantalla", "cod": 'nota = 4\nif nota >= 5:\n    print("Bien")\nelse:\n    print("Otra vez")', "bien": "Otra vez", "si": "4 no llega a 5, así que va por el else.", "fallos": {"bien": "Bien solo sale con un 5 o más. Con un 4 va por el else: Otra vez."}, "no": "4 no llega a 5, así que va por el else: Otra vez."},
    {"t": "ordena", "q": "Ordena el programa para que salga esto", "sale": "Calor", "lineas": ["temp = 35", "if temp > 30:", '    print("Calor")', "else:", '    print("Fresco")'], "si": "Lo que va con sangría pertenece al if o al else de encima.", "no": "Primero la temperatura, luego el if con Calor debajo, y el else con Fresco debajo."},
    {"t": "elige", "q": "Mira bien el símbolo. ¿Qué sale?", "cod": 'nota = 5\nif nota > 5:\n    print("Aprobado")\nprint("Fin")', "si": "5 no es mayor que 5. Y Fin sale siempre, porque está fuera del if.",
     "ops": [["Fin"], ["Aprobado\nFin", "> es «mayor que», y 5 no es mayor que 5. Haría falta >="], ["Nada", "El último print no tiene sangría: está fuera del if y sale siempre."]]}]},

  {"id": "elif", "icono": "and", "nombre": "Varias opciones", "tema": "elif, and y or",
   "idea": "elif añade otra pregunta. and pide que se cumplan las dos cosas; con or basta una.",
   "demos": [
    {"antes": 0, "cod": ["nota = 8", "if nota >= 9:", '    print("Sobresaliente")', "elif nota >= 5:", '    print("Aprobado")', "else:", '    print("Suspenso")'], "pasos": [
      "Guarda 8 en nota.",
      "Primera pregunta: ¿8 llega a 9? No, así que pasa a la siguiente.",
      "elif es otra pregunta, por si falla la de antes. ¿8 llega a 5? Sí.",
      "Muestra Aprobado y se salta el resto: solo entra en una opción."]},
    {"antes": 3, "cod": ["edad = 20", "carnet = True", "if edad >= 18 and carnet:", '    print("Puedes conducir")'], "pasos": [
      "Guarda la edad.",
      "True significa verdadero. Lo contrario es False.",
      "and exige que se cumplan las dos cosas. Se cumplen, así que entra.",
      "Con or en vez de and bastaría con que se cumpliera una."]}],
   "ej": [
    {"t": "elige", "q": "¿Qué sale en pantalla?", "cod": 'nota = 6\nif nota >= 9:\n    print("A")\nelif nota >= 5:\n    print("B")\nelse:\n    print("C")', "si": "6 no llega a 9, pero sí a 5.",
     "ops": [["B"], ["A", "Para la A hace falta un 9 o más, y hay un 6."], ["B\nC", "Cuando una opción se cumple, las demás se saltan."]]},
    {"t": "hueco", "q": "Añade una segunda pregunta", "cod": 'n = 0\nif n > 0:\n    print("Positivo")\n___ n == 0:\n    print("Cero")', "sale": "Cero", "si": "elif pregunta otra cosa cuando la primera no se cumple.",
     "ops": [["elif"], ["else", "else no lleva condición. Para preguntar otra cosa se usa elif."], ["else if", "Así se escribe en otros lenguajes. En Python va junto: elif."]]},
    {"t": "caza", "q": "Hay un bug. Toca la línea que falla", "lin": ["hora = 15", "if hora < 12:", '    print("Buenos días")', "else hora < 20:", '    print("Buenas tardes")'], "bien": 3, "arreglo": "elif hora < 20:", "si": "else no lleva condición. Con condición es elif.", "no": "Falla la línea 4: else no puede llevar condición. Tendría que ser elif."},
    {"t": "escribe", "q": "Escribe lo que sale en pantalla", "cod": 'edad = 15\ndinero = 20\nif edad >= 18 and dinero >= 10:\n    print("Entra")\nelse:\n    print("Fuera")', "bien": "Fuera", "si": "El dinero llega, pero la edad no. Con and hacen falta las dos.", "fallos": {"entra": "Con and tienen que cumplirse las dos. El dinero llega, pero la edad no."}, "no": "La edad no llega a 18, y and pide las dos cosas: sale Fuera."},
    {"t": "elige", "q": "Ahora con or. ¿Qué sale?", "cod": 'dia = "sábado"\nif dia == "sábado" or dia == "domingo":\n    print("Fiesta")\nelse:\n    print("Clase")', "si": "Con or basta con que se cumpla una.",
     "ops": [["Fiesta"], ["Clase", "Con or basta con que se cumpla una, y es sábado."], ["Fiesta\nClase", "Solo sale una: o entra en el if o entra en el else."]]},
    {"t": "ordena", "q": "Ordena el programa para que salga esto", "sale": "Medio", "lineas": ["n = 5", "if n > 8:", '    print("Alto")', "elif n > 3:", '    print("Medio")'], "si": "El if va siempre antes que el elif.", "no": "Primero n, luego el if con Alto debajo y después el elif con Medio debajo."}]},

  {"id": "for", "icono": "for", "nombre": "Repetir", "tema": "for y range",
   "idea": "for repite lo que tiene sangría. range(3) da tres vueltas: 0, 1 y 2.",
   "demos": [
    {"antes": 0, "cod": ["for i in range(3):", "    print(i)", 'print("Fin")'], "pasos": [
      "range(3) prepara tres vueltas. En la primera, i vale 0.",
      "Muestra i. Python empieza a contar en 0.",
      "Vuelve arriba: ahora i vale 1.",
      "Muestra 1.",
      "Última vuelta: i vale 2.",
      "Muestra 2. Han sido tres vueltas: 0, 1 y 2.",
      "Ya no quedan vueltas, así que sale del bucle.",
      "Esta línea no tiene sangría: sale una sola vez, al final."]},
    {"antes": 4, "cod": ["total = 0", "for n in [5, 10]:", "    total = total + n", "print(total)"], "pasos": [
      "Una caja para ir sumando. Empieza en 0.",
      "Aquí no hay range: n toma los valores que le damos. El primero es 5.",
      "Suma 5 a lo que había: total pasa a 5.",
      "Siguiente valor: 10.",
      "Suma 10: total pasa a 15.",
      "No quedan valores, así que sale del bucle.",
      "Muestra la suma, ya terminada."]}],
   "ej": [
    {"t": "elige", "q": "¿Qué sale en pantalla?", "cod": 'for i in range(3):\n    print("Ja")', "si": "range(3) hace que se repita 3 veces.",
     "ops": [["Ja\nJa\nJa"], ["Ja", "El for repite lo que tiene debajo: 3 veces, no una."], ["Ja 3", "El 3 dice cuántas veces se repite, no se muestra."]]},
    {"t": "escribe", "q": "¿Cuál es el último número que sale?", "cod": "for i in range(5):\n    print(i)", "bien": "4", "ultima": True, "si": "Salen 0, 1, 2, 3 y 4: cinco números empezando en 0.", "fallos": {"5": "Son cinco números, pero empieza en 0: el último es 4."}, "no": "Salen 0, 1, 2, 3 y 4. El último es 4."},
    {"t": "caza", "q": "Hay un bug. Toca la línea que falla", "lin": ["for i in range(3):", "print(i)", 'print("Fin")'], "bien": 1, "arreglo": "    print(i)", "si": "Lo que se repite va con sangría, debajo del for.", "no": "Falla la línea 2: lo que se repite tiene que ir con sangría, un poco más a la derecha."},
    {"t": "hueco", "q": "Repite el saludo 4 veces", "cod": 'for i in ___(4):\n    print("Hola")', "sale": "Hola\nHola\nHola\nHola", "si": "range(4) da cuatro vueltas.",
     "ops": [["range"], ["int", "int(4) es solo el número 4, y el for necesita algo que recorrer: range(4)."], ["repeat", "repeat no existe en Python. Las vueltas las da range."]]},
    {"t": "ordena", "q": "Ordena el programa para que sume y salga esto", "sale": "6", "lineas": ["total = 0", "for n in [1, 2, 3]:", "    total = total + n", "print(total)"], "si": "Empiezas en 0, sumas en cada vuelta y lo muestras al final.", "no": "Primero total vale 0, luego el for va sumando, y print va al final, cuando ya está todo sumado."},
    {"t": "elige", "q": "Fíjate en la sangría. ¿Qué sale?", "cod": 'for i in range(2):\n    print("A")\nprint("B")', "si": "Solo se repite lo que tiene sangría. B sale una vez, al final.",
     "ops": [["A\nA\nB"], ["A\nB\nA\nB", "B no tiene sangría: está fuera del for y sale solo una vez, al final."], ["A\nB", "A está dentro del for, y range(2) lo repite dos veces."]]}]},

  {"id": "while", "icono": "while", "nombre": "Repetir mientras", "tema": "while",
   "idea": "while repite mientras la condición se cumpla. Algo tiene que cambiar dentro, o no acaba nunca.",
   "demos": [
    {"antes": 0, "cod": ["cuenta = 2", "while cuenta > 0:", "    print(cuenta)", "    cuenta = cuenta - 1", 'print("Despegue")'], "pasos": [
      "Una cuenta atrás que empieza en 2.",
      "while repite mientras se cumpla la condición. ¿2 es mayor que 0? Sí, entra.",
      "Muestra 2.",
      "Resta 1. Esta línea es la que hace que el bucle acabe algún día.",
      "Vuelve a preguntar: ¿1 es mayor que 0? Sí.",
      "Muestra 1.",
      "Resta otra vez: cuenta se queda en 0.",
      "¿0 es mayor que 0? No. Se acabó el bucle.",
      "Sigue con lo que hay debajo."]}],
   "ej": [
    {"t": "elige", "q": "¿Qué sale en pantalla?", "cod": "n = 1\nwhile n < 3:\n    print(n)\n    n = n + 1", "si": "Cuando n llega a 3, ya no es menor que 3 y para.",
     "ops": [["1\n2"], ["1\n2\n3", "Cuando n vale 3, 3 < 3 no se cumple y para antes de mostrarlo."], ["1", "Repite mientras n sea menor que 3: con n = 2 da otra vuelta."]]},
    {"t": "hueco", "q": "Haz una cuenta atrás", "cod": "n = 3\n___ n > 0:\n    print(n)\n    n = n - 1", "sale": "3\n2\n1", "si": "while repite mientras n sea mayor que 0.",
     "ops": [["while"], ["if", "if lo haría una sola vez. Para repetir hace falta while."], ["for", "for recorre algo usando in. Para repetir mientras se cumpla algo, while."]]},
    {"t": "caza", "q": "Este bucle no acaba nunca. Toca la línea culpable", "lin": ["n = 1", "while n < 4:", "    print(n)", "    n = n - 1"], "bien": 3, "arreglo": "    n = n + 1", "si": "Restando, n nunca llega a 4. Hay que sumar.", "no": "La culpable es la línea 4: resta, así que n se aleja del 4 y nunca llega."},
    {"t": "escribe", "q": "Escribe lo que sale en pantalla", "cod": "n = 10\nwhile n > 5:\n    n = n - 2\nprint(n)", "bien": "4", "si": "Va de 10 a 8, a 6 y a 4. Con 4 ya para.", "fallos": {"5": "Baja de 2 en 2: 10, 8, 6, 4. Nunca pasa por 5.", "6": "Con 6 todavía se cumple 6 > 5, así que da otra vuelta y queda 4."}, "no": "Baja de 2 en 2: 10, 8, 6 y 4. Con 4 ya no es mayor que 5 y para."},
    {"t": "ordena", "q": "Ordena el programa para que salga esto", "sale": "2\n1\nYa", "lineas": ["n = 2", "while n > 0:", "    print(n)", "    n = n - 1", 'print("Ya")'], "si": "Primero muestra y luego resta.", "no": "Dentro del while primero se muestra n y luego se resta. Ya va fuera, al final."},
    {"t": "elige", "q": "Mira cuánto vale n al empezar. ¿Qué sale?", "cod": 'n = 0\nwhile n > 0:\n    print("Hola")\n    n = n - 1\nprint("Fin")', "si": "La condición no se cumple ni la primera vez, así que no entra.",
     "ops": [["Fin"], ["Hola\nFin", "Antes de entrar pregunta: 0 > 0 no se cumple, así que no entra ni una vez."], ["Nada", "El último print está fuera del while y sale siempre."]]}]},
 ]},

 {"nombre": "Organizar el código", "escena": "noche", "lecciones": [
  {"id": "listas", "icono": "[ ]", "nombre": "Listas", "tema": "posiciones, append y len",
   "idea": "Una lista guarda varias cosas en orden. La primera está en la posición 0.",
   "demos": [
    {"antes": 0, "cod": ['frutas = ["pera", "kiwi"]', "print(frutas[0])", 'frutas.append("mango")', "print(len(frutas))"], "pasos": [
      "Los corchetes crean una lista: varias cosas en una sola caja.",
      "Entre corchetes pides una posición. Se cuenta desde 0, así que 0 es la primera.",
      "append añade algo al final de la lista.",
      "len dice cuántas cosas hay."]}],
   "ej": [
    {"t": "elige", "q": "¿Qué sale en pantalla?", "cod": 'colores = ["rojo", "azul", "verde"]\nprint(colores[1])', "si": "Se cuenta desde 0: la posición 1 es la segunda.",
     "ops": [["azul"], ["rojo", "rojo está en la posición 0. La 1 es la segunda: azul."], ["verde", "verde está en la posición 2. La 1 es la segunda: azul."]]},
    {"t": "hueco", "q": "Añade un 9 al final de la lista", "cod": "notas = [7, 5]\nnotas.___(9)\nprint(notas)", "sale": "[7, 5, 9]", "si": "append añade al final.",
     "ops": [["append"], ["add", "Las listas no tienen add. Para añadir al final se usa append."], ["push", "push es de otros lenguajes. En Python es append."]]},
    {"t": "caza", "q": "Hay un bug. Toca la línea que falla", "lin": ['animales = ["gato", "perro"]', "print(animales[0])", "print(animales[2])"], "bien": 2, "arreglo": "print(animales[1])", "si": "Hay dos animales, en las posiciones 0 y 1. La 2 no existe.", "no": "Falla la línea 3: con dos animales solo hay posiciones 0 y 1. La 2 no existe."},
    {"t": "escribe", "q": "Escribe lo que sale en pantalla", "cod": "n = [4, 8, 15]\nprint(len(n))", "bien": "3", "si": "len cuenta cuántas cosas hay en la lista.", "fallos": {"2": "La última posición es la 2, pero cosas hay 3: 4, 8 y 15.", "15": "len cuenta cuántas cosas hay; no muestra la última."}, "no": "En la lista hay tres números, así que len da 3."},
    {"t": "elige", "q": "Una posición también se puede cambiar. ¿Qué sale?", "cod": "n = [1, 2, 3]\nn[0] = 9\nprint(n)", "si": "Cambia lo que había en la posición 0.",
     "ops": [["[9, 2, 3]"], ["[9, 1, 2, 3]", "No añade nada: sustituye lo que había en la posición 0."], ["[1, 2, 3]", "La segunda línea cambia la posición 0: el 1 pasa a ser 9."]]},
    {"t": "ordena", "q": "Ordena el programa para que salga esto", "sale": "leche", "lineas": ['compra = ["pan"]', 'compra.append("leche")', "print(compra[1])"], "si": "Creas la lista, añades y luego la usas.", "no": "Primero creas la lista, luego añades leche, y ya puedes pedir la posición 1."}]},

  {"id": "recorrer", "icono": "in", "nombre": "Recorrer listas", "tema": "for con listas",
   "idea": "for … in recorre la lista: en cada vuelta te da la siguiente cosa.",
   "demos": [
    {"antes": 0, "cod": ['nombres = ["Ana", "Leo"]', "for nombre in nombres:", '    print("Hola " + nombre)'], "pasos": [
      "Una lista con dos nombres.",
      "for coge el primero y lo guarda en nombre.",
      "Saluda a Ana.",
      "Siguiente vuelta: ahora nombre es Leo.",
      "Saluda a Leo con la misma línea de código.",
      "No quedan nombres: el bucle termina."]},
    {"antes": 2, "cod": ["notas = [4, 7]", "bien = 0", "for nota in notas:", "    if nota >= 5:", "        bien = bien + 1", "print(bien)"], "pasos": [
      "Queremos saber cuántas notas aprueban.",
      "bien es el contador. Empieza en 0.",
      "Coge la primera nota: 4.",
      "¿4 llega a 5? No, así que no cuenta.",
      "Siguiente nota: 7.",
      "¿7 llega a 5? Sí, entra.",
      "Suma 1 al contador.",
      "No quedan notas.",
      "Muestra cuántas aprueban."]}],
   "ej": [
    {"t": "elige", "q": "¿Qué sale en pantalla?", "cod": "for n in [2, 4]:\n    print(n * 10)", "si": "En cada vuelta, n es el siguiente número de la lista.",
     "ops": [["20\n40"], ["60", "No los suma: muestra el resultado de cada vuelta por separado."], ["2\n4", "En cada vuelta multiplica por 10 antes de mostrar."]]},
    {"t": "hueco", "q": "Recorre la lista de letras", "cod": 'letras = ["a", "b"]\nfor letra ___ letras:\n    print(letra)', "sale": "a\nb", "si": "in significa «en»: para cada letra en letras.",
     "ops": [["in"], ["of", "of es de otros lenguajes. En Python es in."], ["=", "Con = guardas un valor. Para recorrer se usa in."]]},
    {"t": "escribe", "q": "Escribe lo que sale en pantalla", "cod": "notas = [3, 8, 6]\nbien = 0\nfor nota in notas:\n    if nota >= 5:\n        bien = bien + 1\nprint(bien)", "bien": "2", "si": "Cuenta el 8 y el 6. El 3 no llega a 5.", "fallos": {"3": "Hay tres notas, pero el 3 no llega a 5 y no se cuenta.", "14": "No suma las notas: suma 1 por cada una que llega a 5."}, "no": "Llegan a 5 el 8 y el 6, así que bien vale 2."},
    {"t": "caza", "q": "Hay un bug. Toca la línea que falla", "lin": ["edades = [15, 18]", "for edad in edades", "    print(edad)"], "bien": 1, "arreglo": "for edad in edades:", "si": "El for, como el if, acaba en dos puntos.", "no": "Falla la línea 2: el for, igual que el if, acaba en dos puntos."},
    {"t": "ordena", "q": "Encuentra el número mayor. Tiene que salir 9", "sale": "9", "lineas": ["mayor = 0", "for n in [3, 9, 5]:", "    if n > mayor:", "        mayor = n", "print(mayor)"], "si": "Cada vez que aparece uno más grande, lo guarda.", "no": "Empieza con mayor en 0, recorre la lista, compara, guarda si es más grande y lo muestra al final."},
    {"t": "elige", "q": "Mira qué hay dentro del print. ¿Qué sale?", "cod": 'for x in ["sí", "no"]:\n    print("Hola")', "si": "Da dos vueltas, y en cada una muestra Hola.",
     "ops": [["Hola\nHola"], ["sí\nno", "Para eso habría que poner print(x). Aquí muestra siempre Hola."], ["Hola", "La lista tiene dos cosas, así que da dos vueltas."]]}]},

  {"id": "funciones", "icono": "def", "nombre": "Crear funciones", "tema": "def y parámetros",
   "idea": "def pone nombre a un trozo de código. Se ejecuta cuando lo llamas, con sus paréntesis.",
   "demos": [
    {"antes": 0, "cod": ["def saluda():", '    print("Hola")', "saluda()", "saluda()"], "pasos": [
      "def crea una función: le pone nombre a un trozo de código. Todavía no se ejecuta.",
      "Con su nombre y los paréntesis la llamas. Python salta a la función.",
      "Hace lo que hay dentro y vuelve.",
      "La puedes llamar las veces que quieras.",
      "Y vuelve a hacer lo mismo."]},
    {"antes": 2, "cod": ["def saluda(nombre):", '    print("Hola " + nombre)', 'saluda("Ana")', 'saluda("Leo")'], "pasos": [
      "Esta función necesita un dato. Dentro lo llamará nombre.",
      "La llamas y le das Ana.",
      "Dentro, nombre vale Ana.",
      "La misma función con otro dato.",
      "Ahora nombre vale Leo."]}],
   "ej": [
    {"t": "elige", "q": "¿Qué sale en pantalla?", "cod": 'def avisa():\n    print("Cuidado")\nprint("Listo")', "si": "La función existe, pero nadie la llama.",
     "ops": [["Listo"], ["Cuidado\nListo", "La función está creada, pero nadie la llama con avisa()."], ["Nada", "El último print está fuera de la función y sí se ejecuta."]]},
    {"t": "hueco", "q": "Crea la función saluda", "cod": '___ saluda():\n    print("Hola")\nsaluda()', "sale": "Hola", "si": "def viene de «definir».",
     "ops": [["def"], ["function", "function es de otros lenguajes, como JavaScript. En Python es def."], ["func", "func no existe en Python. Es def, de «definir»."]]},
    {"t": "caza", "q": "Hay un bug. Toca la línea que falla", "lin": ["def doble(n):", "    print(n * 2)", "doble()"], "bien": 2, "arreglo": "doble(4)", "si": "La función pide un número, y hay que dárselo al llamarla.", "no": "Falla la línea 3: doble necesita un número y no se lo das. Por ejemplo, doble(4)."},
    {"t": "escribe", "q": "Escribe lo que sale en pantalla", "cod": "def suma(a, b):\n    print(a + b)\nsuma(2, 5)", "bien": "7", "si": "a vale 2 y b vale 5.", "fallos": {"25": "No llevan comillas, así que son números y se suman: 7."}, "no": "a vale 2 y b vale 5, así que muestra 7."},
    {"t": "ordena", "q": "Ordena el programa para que salga esto", "sale": "Hola Mar", "lineas": ["def saluda(nombre):", '    print("Hola " + nombre)', 'saluda("Mar")'], "si": "Primero creas la función y luego la llamas.", "no": "Primero se crea la función con def, y después se llama."},
    {"t": "elige", "q": "Se llama dos veces. ¿Qué sale?", "cod": "def siguiente(n):\n    print(n + 1)\nsiguiente(1)\nsiguiente(10)", "si": "Cada llamada usa su propio dato.",
     "ops": [["2\n11"], ["2", "Hay dos llamadas, así que muestra dos resultados."], ["1\n10", "Dentro suma 1 antes de mostrar."]]}]},

  {"id": "return", "icono": "ret", "nombre": "Devolver resultados", "tema": "return",
   "idea": "return devuelve un resultado para que lo uses fuera de la función.",
   "demos": [
    {"antes": 0, "cod": ["def doble(n):", "    return n * 2", "r = doble(4)", "print(r + 1)"], "pasos": [
      "Una función que calcula el doble de un número.",
      "La llamas con un 4 y Python salta dentro.",
      "return devuelve el resultado, 8, y se guarda en r. No muestra nada en pantalla.",
      "Ahora puedes seguir usando ese resultado."]}],
   "ej": [
    {"t": "elige", "q": "¿Qué sale en pantalla?", "cod": "def doble(n):\n    return n * 2\nprint(doble(5))", "si": "La función devuelve 10 y print lo muestra.",
     "ops": [["10"], ["5", "5 es lo que entra. La función devuelve el doble."], ["n * 2", "Python hace la cuenta antes de devolverla."]]},
    {"t": "hueco", "q": "Haz que la función devuelva la suma", "cod": "def suma(a, b):\n    ___ a + b\nprint(suma(1, 2))", "sale": "3", "si": "return devuelve el resultado a quien la llamó.",
     "ops": [["return"], ["print", "print solo muestra cosas, y lleva paréntesis. Para devolver se usa return."], ["def", "def crea funciones. Para devolver un resultado se usa return."]]},
    {"t": "escribe", "q": "Escribe lo que sale en pantalla", "cod": "def mitad(n):\n    return n // 2\nx = mitad(10)\nprint(x + 1)", "bien": "6", "si": "mitad devuelve 5, y luego se suma 1.", "fallos": {"5": "mitad devuelve 5, pero al mostrarlo se le suma 1."}, "no": "mitad(10) devuelve 5, y 5 + 1 son 6."},
    {"t": "caza", "q": "Hay un bug. Toca la línea que falla", "lin": ["def area(base, alto):", "    return base * alto", "print(area(3))"], "bien": 2, "arreglo": "print(area(3, 2))", "si": "La función pide dos datos, y solo recibía uno.", "no": "Falla la línea 3: area pide dos datos, base y alto, y solo recibe uno."},
    {"t": "elige", "q": "Hay algo después del return. ¿Qué sale?", "cod": 'def prueba():\n    return 1\n    print("Hola")\nprint(prueba())', "si": "return sale de la función al momento. Lo de después no se ejecuta.",
     "ops": [["1"], ["Hola\n1", "return sale de la función al momento, así que no llega a ese print."], ["1\nHola", "Lo que va después del return no se ejecuta nunca."]]},
    {"t": "ordena", "q": "Ordena el programa para que salga esto", "sale": "12", "lineas": ["def triple(n):", "    return n * 3", "r = triple(4)", "print(r)"], "si": "Crear, llamar, guardar y mostrar.", "no": "Primero creas la función, luego la llamas y guardas el resultado en r, y al final lo muestras."}]},
 ]},
]
