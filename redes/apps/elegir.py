#!/usr/bin/env python3
"""Reels de las apps de Javertix: qué toca hoy y limpieza.

  python3 redes/apps/elegir.py                 # propone app, ángulo y grabación para hoy (JSON)
  python3 redes/apps/elegir.py --usada ID      # apunta en historial.json que la grabación ID ya se ha usado y la borra
  python3 redes/apps/elegir.py --limpiar       # borra grabaciones de más de 21 días

Reglas de rotación (apps.json):
- Solo apps con "activa": true y con alguna grabación disponible en grabaciones/.
- Si una app tiene "prioridad_hasta" (AAAA-MM-DD) y aún no ha pasado, sale un día sí y otro no.
- Si no, la app que hace más tiempo que no sale; dentro de la app, el ángulo menos usado.
"""
import datetime as dt
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
GRAB = AQUI / "grabaciones"
HIST = AQUI / "historial.json"


def cargar():
    apps = json.loads((AQUI / "apps.json").read_text(encoding="utf-8"))["apps"]
    hist = json.loads(HIST.read_text(encoding="utf-8")) if HIST.exists() else []
    return apps, hist


def disponibles():
    out = {}
    for f in sorted(GRAB.glob("*.json")):
        m = json.loads(f.read_text(encoding="utf-8-sig"))
        if f.with_suffix(".mp4").exists():
            out.setdefault((m["app"], m["angulo"]), []).append(m)
    return out


def elegir(hoy=None):
    hoy = hoy or dt.date.today()
    apps, hist = cargar()
    disp = disponibles()
    activas = [a for a in apps if a.get("activa", True) and any((a["id"], an["id"]) in disp for an in a["angulos"])]
    if not activas:
        return {"error": "no hay grabaciones disponibles de ninguna app activa"}
    ultima = {}
    for h in hist:
        ultima[h["app"]] = max(ultima.get(h["app"], ""), h["fecha"])
    ayer = (hoy - dt.timedelta(days=1)).isoformat()
    prio = [a for a in activas if a.get("prioridad_hasta") and a["prioridad_hasta"] >= hoy.isoformat() and ultima.get(a["id"], "") < ayer]
    app = prio[0] if prio else sorted(activas, key=lambda a: (ultima.get(a["id"], ""), a["id"]))[0]
    usos = {}
    for h in hist:
        if h["app"] == app["id"]:
            usos[h["angulo"]] = usos.get(h["angulo"], 0) + 1
    angs = [an for an in app["angulos"] if (app["id"], an["id"]) in disp]
    an = sorted(angs, key=lambda x: (usos.get(x["id"], 0), x["id"]))[0]
    g = sorted(disp[(app["id"], an["id"])], key=lambda m: m["fecha"])[0]
    previos = [h for h in hist if h["app"] == app["id"]][-6:]
    return {"app": {k: v for k, v in app.items() if k != "angulos"}, "angulo": an, "grabacion": g,
            "veces_que_ha_salido_este_angulo": usos.get(an["id"], 0), "ultimos_de_esta_app": previos}


def usada(gid):
    apps, hist = cargar()
    m = json.loads((GRAB / f"{gid}.json").read_text(encoding="utf-8-sig"))
    hist.append({"fecha": dt.date.today().isoformat(), "app": m["app"], "angulo": m["angulo"], "grabacion": gid})
    HIST.write_text(json.dumps(hist[-400:], ensure_ascii=False, indent=1), encoding="utf-8")
    for ext in (".mp4", ".json"):
        (GRAB / f"{gid}{ext}").unlink(missing_ok=True)


def limpiar():
    corte = dt.datetime.now() - dt.timedelta(days=21)
    for f in GRAB.glob("*.json"):
        m = json.loads(f.read_text(encoding="utf-8-sig"))
        if dt.datetime.fromisoformat(m["fecha"][:19]) < corte:
            f.unlink(); f.with_suffix(".mp4").unlink(missing_ok=True)


if __name__ == "__main__":
    if "--usada" in sys.argv:
        usada(sys.argv[sys.argv.index("--usada") + 1])
    elif "--limpiar" in sys.argv:
        limpiar()
    else:
        print(json.dumps(elegir(), ensure_ascii=False, indent=1))
