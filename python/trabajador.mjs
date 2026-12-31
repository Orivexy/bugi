/* Python en el navegador, en un hilo aparte para que un programa sin fin no bloquee la página */
import { loadPyodide } from "./pyodide.mjs";
const version = new URL(import.meta.url).search;
let cargado = false;
// Si se corta la descarga del .wasm, loadPyodide no termina nunca: el aviso solo llega por aquí
addEventListener("unhandledrejection", e => { if (!cargado) postMessage({ roto: String(e.reason) }); });
const listo = (async () => {
  const [py, motor] = await Promise.all([loadPyodide({ jsglobals: {} }), fetch("motor.py" + version).then(r => { if (!r.ok) throw Error("motor"); return r.text(); })]);
  py.FS.writeFile("motor.py", motor);
  py.runPython("import sys, json\nsys.path.insert(0, '.')\nimport motor\ndef pide(t):\n    p = json.loads(t)\n    return json.dumps(motor.corre(p['codigo'], p.get('resp') or [], p.get('mapa'), nombres=p.get('nombres')))");
  // Los programas compartidos por enlace no son de fiar: sin red, sin almacenamiento y sin acceso a JavaScript
  for (const n of ["fetch", "XMLHttpRequest", "WebSocket", "EventSource", "indexedDB", "caches", "BroadcastChannel", "Worker", "importScripts", "WebTransport"])
    for (let o = self; o; o = Object.getPrototypeOf(o)) if (Object.hasOwn(o, n)) { try { Object.defineProperty(o, n, { value: undefined }); } catch {} }
  py.runPython("for m in ['js', 'pyodide_js', 'pyodide.http', *(k for k in sys.modules if k.split('.')[0] in ('js', 'pyodide', '_pyodide', 'pyodide_js', '_pyodide_core'))]:\n    sys.modules[m] = None");
  return py.globals.get("pide");
})();
listo.then(() => { cargado = true; postMessage({ listo: true }); }, e => postMessage({ roto: String(e) }));
onmessage = async ({ data }) => {
  const pide = await listo;
  try { postMessage({ id: data.id, r: JSON.parse(pide(JSON.stringify(data))) }); }
  catch (e) { postMessage({ id: data.id, fallo: String(e) }); }
};
