"""Arma una guía de lectura en un solo archivo a partir de las cápsulas del atajo.

Uso, desde la raíz del atajo:
  python3 herramientas/armar_guia.py es ../curso.md
  python3 herramientas/armar_guia.py en ../curso.en.md
La guía repite el texto de las cápsulas, sus preguntas con la respuesta plegada y
las fuentes. Las prácticas y las soluciones siguen en proyecto/, aparte.
"""

import ast
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lang, salida = sys.argv[1], sys.argv[2]
E = lang == "en"
REL = os.path.relpath(RAIZ, os.path.dirname(os.path.abspath(salida)))  # p. ej. "atajo"


def leer(ruta):
    with open(os.path.join(RAIZ, ruta), encoding="utf-8") as f:
        return f.read()


def codigo(marca):
    """Reemplaza {codigo:ruta:f1,f2} por esas funciones, copiadas tal cual del archivo.

    Así el apéndice de la guía nunca queda desfasado del código que corre.
    """
    ruta, nombres = marca.group(1), marca.group(2).split(",")
    fuente = leer(ruta)
    funciones = {n.name: n for n in ast.parse(fuente).body if isinstance(n, ast.FunctionDef)}
    faltan = [n for n in nombres if n not in funciones]
    if faltan:
        sys.exit(f"{ruta}: no encuentro {faltan}")
    trozos = [ast.get_source_segment(fuente, funciones[n]) for n in nombres]
    return "```python\n" + "\n\n\n".join(trozos) + "\n```"


def sin_frontmatter(md):
    return re.sub(r"^---\n.*?\n---\n", "", md, flags=re.S)


def tarjetas(md):
    md = sin_frontmatter(md)
    md = re.sub(r"^## (.+?)\s*\{[a-z]+\}\s*$", r"#### \1", md, flags=re.M)
    md = re.sub(r"^## (.+)$", r"#### \1", md, flags=re.M)
    md = md.replace("==", "**")
    # Las rutas del proyecto quedan relativas a la guía.
    md = re.sub(r"`proyecto/", f"`{REL}/proyecto/", md)
    return md.strip()


plan = json.loads(leer("capsulas.json"))
en = json.loads(leer("capsulas.en.json"))
recursos = {r["id"]: r for r in json.loads(leer("recursos.json"))["recursos"]}
recursos_en = json.loads(leer("recursos.en.json"))["recursos"]
T = {
    "es": dict(pregunta="Pregunta", respuesta="Respuesta modelo", correcta="Respuesta correcta", por_que="Por qué",
               fuentes="Fuentes", repaso="Para el repaso", minutos="min", practica="Práctica del bloque",
               practica_txt="Consignas en `{rel}/proyecto/practicas.md`, unidad {n}. Soluciones razonadas en `{rel}/proyecto/soluciones.md`."),
    "en": dict(pregunta="Question", respuesta="Sample answer", correcta="Correct answer", por_que="Why",
               fuentes="Sources", repaso="For review", minutos="min", practica="Block practice",
               practica_txt="Instructions in `{rel}/proyecto/practicas.en.md`, unit {n}. Worked solutions in `{rel}/proyecto/soluciones.en.md`."),
}[lang]


def pregunta(p, pe):
    enun = pe["enunciado"] if pe else p["enunciado"]
    expl = pe["explicacion"] if pe else p["explicacion"]
    out = [f"> **{T['pregunta']}.** {enun}", ">"]
    if p["tipo"] == "opcion":
        ops = pe["opciones"] if pe else p["opciones"]
        for i, o in enumerate(ops):
            out.append(f"> {chr(97 + i)}) {o}  ")
        out.append("")
        res = f"{T['correcta']}: {chr(97 + p['correcta'])}) {ops[p['correcta']]}"
    else:
        out.append("")
        res = f"{T['respuesta']}: " + (pe["respuesta_modelo"] if pe else p["respuesta_modelo"])
    out += ["<details>", f"<summary>{T['respuesta']}</summary>", "", res, "", f"{T['por_que']}: {expl}", "", "</details>", ""]
    return "\n".join(out)


partes = [sin_frontmatter(leer(f"herramientas/guia-portada{'.en' if E else ''}.md")).strip().replace("{rel}", REL), ""]
total = 0
for u in plan["unidades"]:
    udir = f"unidades/{u['numero']:02d}-{u['id']}"
    tu = en["unidades"][u["id"]]["titulo"] if E else u["titulo"]
    mins = 0
    bloque = []
    for c in u["capsulas"]:
        base = f"{udir}/{c['carpeta']}"
        cap = json.loads(leer(f"{base}/capsula.json"))
        cap_en = json.loads(leer(f"{base}/capsula.en.json")) if E else None
        mins += cap["minutos"]
        titulo = cap_en["titulo"] if E else cap["titulo"]
        bloque.append(f"### {u['numero']}.{c['numero']} {titulo} · {cap['minutos']} {T['minutos']}")
        bloque.append("")
        bloque.append(tarjetas(leer(f"{base}/texto{'.en' if E else ''}.md")))
        bloque.append("")
        for p in cap["preguntas"]:
            bloque.append(pregunta(p, cap_en["preguntas"][p["id"]] if E else None))
        fs = []
        for f in cap["fuentes"]:
            r = recursos[f["ref"]]
            nombre = recursos_en[f["ref"]]["titulo"] if E else r["titulo"]
            fs.append(f"[{nombre}]({r['url']})")
        bloque.append(f"*{T['fuentes']}: " + " · ".join(fs) + "*")
        bloque.append("")
        for q in cap.get("repaso", []):
            bloque.append(f"*{T['repaso']}:*")
            bloque.append("")
            bloque.append(pregunta(q, cap_en["repaso"][q["id"]] if E else None))
    total += mins
    partes.append(f"## {u['numero']}. {tu} · {mins} {T['minutos']}")
    partes.append("")
    partes += bloque
    partes.append(f"**{T['practica']}.** " + T["practica_txt"].format(rel=REL, n=u["numero"]))
    partes.append("")
cierre = sin_frontmatter(leer(f"herramientas/guia-cierre{'.en' if E else ''}.md")).strip()
partes.append(re.sub(r"\{codigo:([^:}]+):([^}]+)\}", codigo, cierre).replace("{rel}", REL))
with open(salida, "w", encoding="utf-8") as f:
    f.write("\n".join(partes) + "\n")
print(f"{salida}: {len(plan['unidades'])} unidades, {total} minutos de cápsulas")
