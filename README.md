# Bugi

Aprende Python desde cero, paso a paso: https://orivexy.github.io/bugi/

- **Curso:** 36 lecciones. Cada una explica el código línea a línea y sigue con ejercicios que te dicen por qué has fallado.
- **Jardín:** 40 niveles en los que programas a Bugi con Python.
- **Retos:** 24 programas para escribir enteros, el bug del día y un editor libre que enseña tu código paso a paso.
- **Bichos:** cada tipo de error de Python es un bicho que coleccionas.

El código se ejecuta en tu navegador. No hay cuentas: el progreso se guarda en tu dispositivo.

## Cambiar el curso

- `fuente/lecciones.py` y `fuente/mas_lecciones.py`: lecciones, explicaciones y ejercicios.
- `fuente/niveles.py`: jardín, retos, bug del día y bichos.
- `fuente/motor.py` y `fuente/trabajador.mjs`: ejecutan el código del alumno. `construir.py` los copia a `python/`.
- `fuente/plantilla.html`: diseño y funcionamiento.

```
cd fuente
python construir.py
```

El script ejecuta cada ejercicio en Python, avisa si alguna solución no es correcta y genera `index.html`.

Python en el navegador: [Pyodide](https://github.com/pyodide/pyodide) 314.0.8, sin modificar, con licencia MPL 2.0 (carpeta `python/`).

Tipografías: Gabarito y JetBrains Mono, con licencia SIL Open Font License 1.1.
