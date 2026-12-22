// Anota en cada traducción la huella de su original, después de revisar las dos versiones.
// Uso, desde la raíz del atajo: node herramientas/huellas.mjs <copia de pathsto/app>
import { readFileSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const app = resolve(process.argv[2] ?? "../app");
const dir = resolve(process.argv[3] ?? ".");
const { estadoTraducciones, idiomasDe, leerRaiz, huellaDe } = await import(pathToFileURL(join(app, "tools", "idiomas.mjs")));
const idiomas = idiomasDe(leerRaiz(dir)?.datos);
let cambios = 0;
for (const u of estadoTraducciones(dir, idiomas)) {
  for (const a of u.archivos) {
    if (a.estado === "al-dia") continue;
    const ruta = join(u.dir, a.traduccion);
    const huella = huellaDe(join(u.dir, a.archivo));
    let texto = readFileSync(ruta, "utf8");
    texto = ruta.endsWith(".md")
      ? texto.replace(/^---\noriginal: [^\n]*\n---\n/, `---\noriginal: ${huella}\n---\n`)
      : JSON.stringify({ ...JSON.parse(texto), original: huella }, null, 2).replace(/^\{\n  ([\s\S]*?)\n  "original": "[^"]*"\n\}$/, (m) => m) + "\n";
    if (!ruta.endsWith(".md")) { const d = JSON.parse(texto); const { original, ...resto } = d; texto = JSON.stringify({ original, ...resto }, null, 2) + "\n"; }
    writeFileSync(ruta, texto);
    cambios++;
  }
}
console.log(`huellas actualizadas: ${cambios}`);
