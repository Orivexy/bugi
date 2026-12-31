# Bugi

Aprende Python desde cero, paso a paso: https://orivexy.github.io/bugi/

En español, [inglés](https://orivexy.github.io/bugi/en/), [portugués](https://orivexy.github.io/bugi/pt/) y [francés](https://orivexy.github.io/bugi/fr/). También se traduce el código de los ejemplos.

- **Curso:** 36 lecciones. Cada una explica el código línea a línea y sigue con ejercicios que te dicen por qué has fallado. En «Eres Python» ejecutas tú el programa de cabeza. Al responder dices si lo tienes claro o solo lo crees, y eso decide qué repasas.
- **Riego:** las lecciones hechas se secan con los días y se riegan con un repaso corto.
- **Jardín:** 70 niveles en los que programas a Bugi con Python, y un editor para dibujar el tuyo y compartirlo.
- **Retos:** 48 programas para escribir enteros, 5 proyectos guiados, práctica mezclada, el bug del día y un editor libre que enseña tu código paso a paso.
- **Bichos:** cada tipo de error de Python es un bicho que coleccionas. En «Suelta el bicho» rompes un programa cambiando un solo carácter.
- **Tú:** meta diaria y logros en forma de flores.

El código se ejecuta en tu navegador. El progreso se guarda en tu dispositivo. La cuenta es opcional y sirve para seguir en otro (Supabase, en Fráncfort). La página de planes muestra precios, pero todavía no se puede contratar nada y todo está abierto. Al compartir un jardín o un programa, todo va dentro del enlace.

## Cambiar el curso

- `fuente/lecciones.py` y `fuente/mas_lecciones.py`: lecciones, explicaciones y ejercicios.
- `fuente/niveles.py` y `fuente/mas_niveles.py`: jardín, retos, proyectos, bug del día y bichos. Los niveles de jardín nuevos van siempre al final: el progreso se guarda por posición.
- `fuente/motor.py` y `fuente/trabajador.mjs`: ejecutan el código del alumno. `construir.py` los copia a `python/`.
- `fuente/plantilla.html`: diseño y funcionamiento.
- `fuente/idiomas/`: traducciones. `interfaz.txt` (textos de la pantalla), `codigo.txt` (nombres y frases del código), `en.json`, `pt.json` y `fr.json` (explicaciones) y `ajustes.json` (ejercicios que cambian de un idioma a otro).
- `fuente/servidor/recuperar.ts`: función de Supabase que envía por correo el código para cambiar la contraseña. Necesita dos secretos en el proyecto: `CORREO_USUARIO` (dirección que envía) y `CORREO_CLAVE` (contraseña de aplicación). Con un servidor distinto de Gmail, añade `CORREO_SERVIDOR`. Sin ellos, la página avisa de que aún no se pueden enviar correos.

```
cd fuente
python construir.py
```

El script ejecuta cada ejercicio en Python, en los cuatro idiomas, avisa si alguna solución no es correcta o falta una traducción, y genera las cuatro páginas. Los precios y el cambio de moneda están al principio de `construir.py`.

Python en el navegador: [Pyodide](https://github.com/pyodide/pyodide) 314.0.8, sin modificar, con licencia MPL 2.0 (carpeta `python/`).

Tipografías: Gabarito y JetBrains Mono, con licencia SIL Open Font License 1.1.
