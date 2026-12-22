// Valida este atajo como curso independiente con el validador de la app de Paths To.
// Uso, desde la raíz del atajo: node herramientas/validar.mjs <copia de pathsto/app>
// Adaptado de tools/validar.mjs de pathsto/atajos: pide los dos idiomas completos,
// 2 o 3 minutos y una sola pregunta por cápsula, y traducciones al día.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const app = resolve(process.argv[2] ?? "../app");
const dir = resolve(process.argv[3] ?? ".");
const herramienta = nombre => import(pathToFileURL(join(app, "tools", nombre + ".mjs")));
const { validarContenido } = await herramienta("validar");
const { extraer, tipoJson, frontmatter } = await herramienta("idiomas");
const leer = ruta => readFileSync(ruta, "utf8");
const json = ruta => JSON.parse(leer(ruta));

function comprobarTextos(original, ingles, ruta) {
  if (typeof original === "string") { assert(typeof ingles === "string" && ingles.trim(), ruta); return; }
  if (Array.isArray(original)) { assert(Array.isArray(ingles) && ingles.length === original.length, ruta); return; }
  assert.deepEqual(Object.keys(ingles).sort(), Object.keys(original).sort(), ruta);
  for (const [clave, valor] of Object.entries(original)) comprobarTextos(valor, ingles[clave], ruta + "." + clave);
}

const plan = json(join(dir, "capsulas.json"));
assert.equal(plan.repo, "pathsto/shortcuts_langchain");
assert.equal(plan.licencia, "CC-BY-SA-4.0");
assert.deepEqual(plan.idiomas, ["es", "en"]);
const { errores, avisos, traducciones } = validarContenido(dir, plan.repo, new Map());
for (const aviso of avisos) console.warn("aviso: " + aviso);
assert(!errores.length, errores.join("\n"));
let capsulas = 0;
for (const unidad of plan.unidades) for (const pieza of unidad.capsulas) { assert(pieza.carpeta, pieza.titulo); capsulas++; }
for (const unidad of traducciones) {
  for (const archivo of unidad.archivos) {
    const ruta = join(unidad.dir, archivo.traduccion);
    assert.equal(archivo.estado, "al-dia", ruta + " · " + archivo.estado + " · " + archivo.huella);
    assert(!archivo.avisos.length, ruta + " · " + archivo.avisos.join(", "));
    if (ruta.endsWith(".md")) { assert(frontmatter(leer(ruta)).cuerpo.trim(), ruta); continue; }
    const original = json(join(unidad.dir, archivo.archivo));
    const { original: marca, ...textos } = json(ruta);
    comprobarTextos(extraer(tipoJson(archivo.archivo), original), textos, ruta);
    if (archivo.archivo === "capsula.json") {
      assert([2, 3].includes(original.minutos), ruta);
      assert.equal(original.preguntas.length, 1, ruta);
    }
  }
}
console.log(`${plan.id} · ${plan.unidades.length} unidades · ${capsulas} cápsulas · ES/EN OK · avisos: ${avisos.length}`);
