/* Python en el navegador, en un hilo aparte para que un programa sin fin no bloquee la página */
import { loadPyodide } from "./pyodide.mjs";
const version = new URL(import.meta.url).search;
const listo = (async () => {
  const [py, motor] = await Promise.all([loadPyodide(), fetch("motor.py" + version).then(r => { if (!r.ok) throw Error("motor"); return r.text(); })]);
  py.FS.writeFile("motor.py", motor);
  py.runPython("import sys, json\nsys.path.insert(0, '.')\nimport motor\ndef pide(t):\n    p = json.loads(t)\n    return json.dumps(motor.corre(p['codigo'], p.get('resp') or [], p.get('mapa')))");
  return py.globals.get("pide");
})();
listo.then(() => postMessage({ listo: true }), e => postMessage({ roto: String(e) }));
onmessage = async ({ data }) => {
  const pide = await listo;
  try { postMessage({ id: data.id, r: JSON.parse(pide(JSON.stringify(data))) }); }
  catch (e) { postMessage({ id: data.id, fallo: String(e) }); }
};
