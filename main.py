"""Medidor de dispersión: how often you jump between apps. A ring from "foco
total" to "modo ardilla", your focus streak and a gentle nudge when you've
switched too much in 10 minutes."""
import collections
import datetime as dt
import threading
import time

import sys

import fenn

for _s in (sys.stdin, sys.stdout, sys.stderr):  # Fenn speaks UTF-8 JSON
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass
import i18n
import win

app = fenn.Plugin()
cfg = {"alerta": 40, "avisos": True, **(app.load("config", {}) or {})}
EN = {
    "FOCO TOTAL": "TOTAL FOCUS", "Total": "Focus",
    "CONCENTRADO": "FOCUSED", "Concentrado": "Focused",
    "DISPERSO": "SCATTERED", "Disperso": "Scattered",
    "MODO ARDILLA": "SQUIRREL MODE", "Ardilla": "Squirrel",
    "Cambios de app en 10 min": "App switches in 10 min",
    "Racha {t}": "Streak {t}",
    "Llevas {n} cambios de ventana en 10 minutos.": "You've switched windows {n} times in 10 minutes.",
    "Elige una sola cosa, cierra lo que no necesites y dale 15 minutos.":
        "Pick one thing, close what you don't need and give it 15 minutes.",
    "{a} cambios en 10 min · {b} en la última hora": "{a} switches in 10 min · {b} in the last hour",
    "Ahora: {app} desde hace {t}": "Now: {app} for {t}",
    "Racha de foco actual: {t}": "Current focus streak: {t}",
    "CAMBIOS POR MINUTO (ÚLTIMA HORA)": "SWITCHES PER MINUTE (LAST HOUR)",
    "MEJOR RACHA HOY": "BEST STREAK TODAY",
    "desde las {h} · {app}": "from {h} · {app}",
    "CAMBIOS HOY": "SWITCHES TODAY",
    "en {t} activo": "in {t} active",
    "DONDE MÁS ESTÁS": "WHERE YOU SPEND TIME",
    "Avisar a los": "Nudge me at",
    "{n} cambios": "{n} switches",
    "Avisos": "Nudges",
}
T = i18n.Lang(app, EN)
OPTS = [25, 40, 60]
STREAK_MAX = 6          # switches in 5 min still counted as focus

lock = threading.Lock()
switches = collections.deque()             # timestamps (last hour)
day = app.load("dia", {})
st = {"app": "", "since": time.time(), "streak_start": time.time(), "last_alert": 0.0,
      "alert_until": 0.0, "idle": False}


def today():
    return dt.date.today().isoformat()


def day_rec():
    d = day.get(today())
    if not d:
        d = {"cambios": 0, "mejor": 0, "mejor_desde": 0, "mejor_app": "", "activo": 0,
             "apps": {}}
        day.clear()
        day[today()] = d
    return d


def count(window):
    now = time.time()
    return sum(1 for t in switches if now - t <= window)


def label(n10):
    """(state, short state for the big ring, colour, score)"""
    if n10 < 10:
        return T("FOCO TOTAL"), T("Total"), "green", 1.0
    if n10 < 25:
        return T("CONCENTRADO"), T("Concentrado"), "teal", 0.75
    if n10 < cfg["alerta"]:
        return T("DISPERSO"), T("Disperso"), "orange", 0.45
    return T("MODO ARDILLA"), T("Ardilla"), "red", 0.15


def tracker():
    prev = None
    n = 0
    while True:
        time.sleep(1)
        n += 1
        try:
            idle = win.idle_seconds()
            now = time.time()
            with lock:
                d = day_rec()
                if idle > 300:
                    st["idle"] = True
                    st["streak_start"] = now
                    continue
                if st["idle"]:
                    st["idle"] = False
                    st["streak_start"] = now
                if idle < 60:
                    d["activo"] += 1
                fg = win.foreground()
                name = fg[3] if fg else ""
                if not name or (name.lower() in win.SHELL and name.lower() != "explorer") or not fg[4]:
                    continue
                if name != prev:
                    if prev is not None:
                        switches.append(now)
                        d["cambios"] += 1
                    prev = name
                    st["app"], st["since"] = name, now
                d["apps"][name] = d["apps"].get(name, 0) + 1
                while switches and now - switches[0] > 3600:
                    switches.popleft()
                if count(300) > STREAK_MAX:
                    st["streak_start"] = now
                streak = now - st["streak_start"]
                if streak > d["mejor"]:
                    d.update(mejor=streak, mejor_desde=st["streak_start"], mejor_app=name)
                n10 = count(600)
                fire = cfg["avisos"] and n10 >= cfg["alerta"] and now - st["last_alert"] > 900
                if fire:
                    st["last_alert"] = now
                    st["alert_until"] = now + 120
            if fire:
                app.badge_pulse()
                app.show()
                draw()
            if n % 60 == 0:
                with lock:
                    app.save("dia", day)
        except Exception as e:
            app.log(f"tracker: {e}", "error")


def per_minute():
    now = time.time()
    buckets = [0] * 60
    for t in switches:
        k = int((now - t) // 60)
        if 0 <= k < 60:
            buckets[59 - k] += 1
    return buckets


def mmss(s):
    s = int(s)
    h, m = divmod(s // 60, 60)
    return f"{h} h {m:02d} min" if h else f"{m} min"


def draw():
    with lock:
        n10, n60 = count(600), count(3600)
        d = dict(day_rec())
        apps = dict(d["apps"])
        streak = 0 if st["idle"] else time.time() - st["streak_start"]
        cur, cur_since = st["app"], st["since"]
        alert = time.time() < st["alert_until"]
        mins = per_minute()
    name, short, color, score = label(n10)
    app.tile(fenn.row([
        fenn.ring(score, label=str(n10), size=34, color=color, tooltip=T("Cambios de app en 10 min")),
        fenn.column([
            fenn.text(name, bold=True, color=color),
            fenn.text(T("Racha {t}", t=mmss(streak)), size="small", color="dim"),
        ], gap=0),
    ], gap=8, align="center"))

    kids = []
    if alert:
        kids.append(fenn.card([
            fenn.text("🐿️  " + T("Llevas {n} cambios de ventana en 10 minutos.", n=n10), bold=True, color="red"),
            fenn.text(T("Elige una sola cosa, cierra lo que no necesites y dale 15 minutos."),
                      size="small", wrap=True),
        ], padding=10))
    kids.append(fenn.row([
        fenn.ring(score, label=short, size=84, color=color),
        fenn.column([
            fenn.text(name, size="title", bold=True, color=color),
            fenn.text(T("{a} cambios en 10 min · {b} en la última hora", a=n10, b=n60), size="small", color="dim"),
            fenn.text(T("Ahora: {app} desde hace {t}", app=cur or '—', t=mmss(time.time() - cur_since)), size="small"),
            fenn.text(T("Racha de foco actual: {t}", t=mmss(streak)), size="small", color="accent"),
        ], gap=3),
    ], gap=14, align="center"))
    kids.append(fenn.text(T("CAMBIOS POR MINUTO (ÚLTIMA HORA)"), size="small", color="dim", bold=True))
    kids.append(fenn.sparkline(mins, max=max(6, max(mins)), color=color, height=46))
    top = sorted(apps.items(), key=lambda kv: kv[1], reverse=True)[:4]
    best_when = dt.datetime.fromtimestamp(d["mejor_desde"]).strftime("%H:%M") if d["mejor_desde"] else "--"
    kids.append(fenn.grid(3, [
        fenn.card([fenn.text(T("MEJOR RACHA HOY"), size="small", color="dim"),
                   fenn.text(mmss(d["mejor"]), size="title", bold=True),
                   fenn.text(T("desde las {h} · {app}", h=best_when, app=d['mejor_app'] or '—'), size="small", color="faint")],
                  padding=10, gap=2),
        fenn.card([fenn.text(T("CAMBIOS HOY"), size="small", color="dim"),
                   fenn.text(str(d["cambios"]), size="title", bold=True),
                   fenn.text(T("en {t} activo", t=mmss(d['activo'])), size="small", color="faint")],
                  padding=10, gap=2),
        fenn.card([fenn.text(T("DONDE MÁS ESTÁS"), size="small", color="dim")] +
                  [fenn.text(f"{a} · {mmss(s)}", size="small") for a, s in top[:3]] or
                  [fenn.text("—", size="small")], padding=10, gap=2),
    ], gap=8))
    kids.append(fenn.divider())
    kids.append(fenn.row([
        fenn.text(T("Avisar a los"), size="small", color="dim"),
        fenn.chips("alerta", [T("{n} cambios", n=o) for o in OPTS],
                   OPTS.index(cfg["alerta"]) if cfg["alerta"] in OPTS else 1),
        fenn.spacer(),
        fenn.toggle("avisos", cfg["avisos"], label=T("Avisos")),
    ], align="center", gap=8))
    kids.append(fenn.row([fenn.spacer(), T.chips()], align="center"))
    app.page(fenn.column(kids, gap=10, scroll=True))


@T.on_change
def _redraw():
    draw()


@app.on("alerta")
def _(e):
    cfg["alerta"] = OPTS[e["value"]["index"]]
    app.save("config", cfg)
    draw()


@app.on("avisos")
def _(e):
    cfg["avisos"] = bool(e.get("value"))
    app.save("config", cfg)
    draw()


@app.on_message("page_open")
def _(m):
    app.clear_badge()
    draw()


@app.on_message("shutdown")
def _(m):
    app.save("dia", day)


app.every(2, lambda: draw() if app.page_open else None)
app.every(15, draw)
threading.Thread(target=tracker, daemon=True).start()
draw()
app.run()
