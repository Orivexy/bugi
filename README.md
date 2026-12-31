# Bugi

Aprende Python desde cero, paso a paso: https://orivexy.github.io/bugi/

- **Curso:** 36 lecciones. Cada una explica el código línea a línea y sigue con ejercicios que te dicen por qué has fallado.
- **Jardín:** 70 niveles en los que programas a Bugi con Python, y un editor para dibujar el tuyo y compartirlo.
- **Retos:** 48 programas para escribir enteros, 5 proyectos guiados, práctica mezclada, el bug del día y un editor libre que enseña tu código paso a paso.
- **Bichos:** cada tipo de error de Python es un bicho que coleccionas. En «Suelta el bicho» rompes un programa cambiando un solo carácter.
- **Tú:** meta diaria y logros en forma de flores.

El código se ejecuta en tu navegador. No hay cuentas: el progreso se guarda en tu dispositivo. Al compartir un jardín o un programa, todo va dentro del enlace.

## Cambiar el curso

- `fuente/lecciones.py` y `fuente/mas_lecciones.py`: lecciones, explicaciones y ejercicios.
- `fuente/niveles.py` y `fuente/mas_niveles.py`: jardín, retos, proyectos, bug del día y bichos. Los niveles de jardín nuevos van siempre al final: el progreso se guarda por posición.
- `fuente/motor.py` y `fuente/trabajador.mjs`: ejecutan el código del alumno. `construir.py` los copia a `python/`.
- `fuente/plantilla.html`: diseño y funcionamiento.

```
cd fuente
python construir.py
```

El script ejecuta cada ejercicio en Python, avisa si alguna solución no es correcta y genera `index.html`.

Python en el navegador: [Pyodide](https://github.com/pyodide/pyodide) 314.0.8, sin modificar, con licencia MPL 2.0 (carpeta `python/`).

Tipografías: Gabarito y JetBrains Mono, con licencia SIL Open Font License 1.1.
