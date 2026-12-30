"""Tu entrenador.  uv run revisar.py            -> tu progreso y tus códigos
                uv run revisar.py 1          -> revisa el capítulo 1
                uv run revisar.py 1 pista    -> una pista más
                uv run revisar.py 1 solucion -> solo si te la ganaste
"""
import base64, hashlib, importlib, io, json, os, shutil, subprocess, sys, tempfile, zlib
import contextlib, traceback, warnings
from datetime import date, datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
PROGRESO = RAIZ / ".progreso.json"
INTENTOS_MINIMOS = 5
REQUIERE = {1: [], 2: [1], 3: [2], 4: [2], 5: [2], 6: [5], 7: [5], 8: [5]}
ARCHIVOS = {1: ["p1_consumo.py"], 2: ["p2_tumores.py"],
            3: ["manos.py", "p3_entrenar.py"], 4: ["p4_radiografias.py"],
            5: ["emg.py", "p5_emg.py"],
            6: ["adquisicion/adquisicion.ino", "p6_entrenar.py"],
            7: ["p7_exportar.py", "protesis/clasificador.h"], 8: ["app.py"]}
PISTAS = {
    1: ["Multiplica por 1.609 y divide entre 3.785. No hace falta un ciclo.",
        'tabla["name"].str.contains("rx-7") da verdadero o falso por fila; ~ lo invierte.',
        "El MAE es: resta, valor absoluto (np.abs), promedio (.mean()).",
        "make_pipeline(preparar(), LinearRegression()) une preparación y modelo."],
    2: ["prob >= umbral da un arreglo de verdaderos y falsos.",
        "Combina condiciones con & y paréntesis: (a) & (y == 1). Luego .sum().",
        "Sensibilidad = detectados / (detectados + no detectados).",
        "Guarda en una lista los umbrales que cumplen y quédate con max()."],
    3: ["Si restas la muñeca a todos los puntos, la posición desaparece.",
        "El tamaño desaparece al dividir entre la distancia más grande a la muñeca.",
        "np.linalg.norm(p, axis=1) da la distancia de cada punto; .ravel() aplana.",
        "cross_val_score acepta groups=... y cv=LeaveOneGroupOut()."],
    4: ["28 -> 14 -> 7: cada MaxPool2d(2) divide el tamaño entre dos.",
        "Con padding=1 y filtro de 3, Conv2d no cambia el tamaño.",
        "Si tu última convolución tiene 32 canales, el Linear recibe 32*7*7.",
        "Orden: zero_grad, error = perdida(red(x), y), backward, step."],
    5: ["Resta v.mean(axis=0) antes de todo. axis=0 mantiene separados los canales.",
        "np.diff(v, axis=0) da los cambios entre muestras seguidas, para WL.",
        "Hay cruce por cero cuando v[:-1] * v[1:] es negativo.",
        "range(0, len(senal) - VENTANA + 1, PASO) recorre los inicios.",
        "GroupKFold(5) junto con groups=rep evita repartir una repetición."],
    6: ["micros() se desborda: compara con (int32_t)(micros() - siguiente) >= 0.",
        "Suma PERIODO_US a siguiente; no lo reemplaces por micros() o acumulas error.",
        'archivo.stem.split("_") entrega sesión, repetición y gesto.',
        "[gesto] * len(f) repite la etiqueta una vez por ventana."],
    7: ["Reparte el producto: coef*x/desv - coef*media/desv + intercepto.",
        "W = coef / desv. Lo que no multiplica a x se va a b.",
        "En C++ necesitas un primer ciclo para la media y otro para lo demás.",
        "Empieza el mejor puntaje muy negativo, por ejemplo -1e30f."],
    8: ["np.loadtxt acepta directamente el archivo que entrega Streamlit.",
        "st.line_chart acepta una tabla de pandas con dos columnas.",
        "predict_proba da una fila por ventana: promedia con .mean(axis=0).",
        "classes_[posición del máximo] es el nombre del gesto."]}


def exige(condicion, mensaje):
    if not condicion:
        raise AssertionError(mensaje)

def modulo(nombre):
    sys.modules.pop(nombre, None)
    return importlib.import_module(nombre)

def ejecuta(archivo):
    """Corre el programa principal en una copia, sin tocar tus modelos."""
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        for a in RAIZ.glob("*.py"):
            shutil.copy(a, t)
        (t / "modelos").mkdir(); (t / "datos").mkdir()
        r = subprocess.run([sys.executable, archivo], cwd=t, text=True,
                           capture_output=True, timeout=600)
    exige(r.returncode == 0, f"{archivo} se cae al ejecutarlo:\n{r.stderr[-600:]}")
    return r.stdout

# ---------------------------------------------------------------- pruebas
def cap1():
    import numpy as np, pandas as pd
    m = modulo("p1_consumo")
    exige(abs(m.a_km_por_litro(100) - 42.51) < 0.05, "a_km_por_litro(100) debe dar 42.51")
    t = pd.DataFrame({"name": ["a", "mazda rx-7 gs", "b"], "n": [1, 2, 3]})
    rx, resto = m.separar_rx7(t)
    exige(list(rx["n"]) == [2] and list(resto["n"]) == [1, 3],
          "separar_rx7 debe devolver primero el RX-7 y después el resto")
    e = m.error_medio(np.array([10, 20, 30.]), np.array([12, 17, 30.]))
    exige(abs(e - 5 / 3) < 1e-6, f"error_medio dio {e}; con errores 2, 3 y 0 debe dar 1.667")
    r = np.random.default_rng(0); n = 150
    d = pd.DataFrame(r.uniform(1, 100, (n, 6)), columns=m.NUMERICAS)
    d["origin"] = r.choice(["usa", "japan", "europe"], n)
    y = 3 * d["weight"] - d["horsepower"] + 20 * (d["origin"] == "usa")
    mods = m.crear_modelos()
    exige(set(mods) == {"base", "lineal", "bosque"}, "Faltan modelos: base, lineal y bosque")
    err = {k: np.abs(v.fit(d[:100], y[:100]).predict(d[100:]) - y[100:]).mean()
           for k, v in mods.items()}
    exige(err["lineal"] < 1e-6, "El modelo lineal no usa bien las columnas ni 'origin'")
    exige(err["bosque"] < err["base"], "El bosque debería superar a la línea base")
    s = ejecuta("p1_consumo.py")
    exige("2.59" in s and "1.14" in s and "13.0" in s,
          "El programa corre, pero no da los errores esperados. Revisa el TODO 5:\n" + s)

def cap2():
    import numpy as np
    m = modulo("p2_tumores")
    y = np.array([1, 1, 1, 0, 0]); p = np.array([.9, .4, .2, .6, .1])
    exige(tuple(m.contar(y, p, .5)) == (1, 2, 1), "contar() falla con umbral 0.5: se espera (1, 2, 1)")
    exige(tuple(m.contar(y, p, .4))[0] == 2, "Con prob igual al umbral se declara maligno (>=)")
    exige(abs(m.sensibilidad(y, p, .5) - 1 / 3) < 1e-9, "sensibilidad() debe dar 1/3 en el ejemplo")
    exige(abs(m.elegir_umbral(y, p, .6) - .40) < .011, "elegir_umbral debe dar el umbral MÁS ALTO que cumple")
    s = ejecuta("p2_tumores.py")
    exige("60/64" in s and "62/64" in s, "Revisa el TODO 4, el resultado final no coincide:\n" + s)

def cap3():
    import numpy as np, pandas as pd
    m, e = modulo("manos"), modulo("p3_entrenar")
    p = np.random.default_rng(0).uniform(0, 300, (21, 2)); n = np.asarray(m.normalizar(p))
    exige(n.shape == (42,), f"normalizar debe dar 42 números, dio {n.shape}")
    exige(np.allclose(n, m.normalizar(p + [50, -20])), "Si muevo la mano, tus números cambian")
    exige(np.allclose(n, m.normalizar(p * 2.5)), "Si acerco la mano, tus números cambian")
    exige(np.ptp(n) > 0 and not np.allclose(n, m.normalizar(p[::-1])),
          "Dos formas distintas dan los mismos números")
    ruta = RAIZ / "datos/manos.csv"
    exige(ruta.exists(), "Las funciones están bien. Ahora graba: uv run p3_grabar.py 1")
    d = pd.read_csv(ruta, header=None)
    exige(d[0].nunique() >= 3, f"Tienes {d[0].nunique()} sesiones; graba al menos 3")
    c = d.groupby([0, 1]).size()
    exige(d[1].nunique() >= 3 and len(c) == d[0].nunique() * d[1].nunique() and c.min() >= 30,
          "Necesitas 3 gestos y 30 ejemplos de cada uno en cada sesión:\n" + str(c))
    from sklearn.ensemble import RandomForestClassifier
    a = np.asarray(e.evaluar_por_sesion(RandomForestClassifier(50, random_state=0),
                   d.iloc[:, 2:].to_numpy(), d[1], d[0]))
    exige(a.shape == (d[0].nunique(),), "evaluar_por_sesion debe dar un acierto por sesión")
    exige(a.min() >= .8, f"Tu peor sesión llega a {a.min():.0%}; la meta es 80 %. Graba más variado")

def cap4():
    import torch
    from torch import nn
    m = modulo("p4_radiografias"); torch.manual_seed(0)
    red = m.crear_red(); s = red(torch.zeros(5, 1, 28, 28))
    exige(tuple(s.shape) == (5, 1), f"La red debe devolver (5, 1) y devuelve {tuple(s.shape)}")
    exige(sum(isinstance(c, nn.Conv2d) for c in red.modules()) >= 2, "Usa al menos dos Conv2d")
    exige(not any(isinstance(c, nn.Sigmoid) for c in red.modules()),
          "Quita la sigmoide: BCEWithLogitsLoss ya la incluye")
    y = (torch.arange(128) % 2).float().unsqueeze(1); x = torch.rand(128, 1, 28, 28) * .3
    x[:, :, 8:18, 8:18] += y[:, :, None, None] * .7
    lotes = [(x[i:i + 32], y[i:i + 32]) for i in range(0, 128, 32)]
    o = torch.optim.Adam(red.parameters(), lr=1e-3)
    h = [m.entrenar_epoca(red, lotes, nn.BCEWithLogitsLoss(), o, "cpu") for _ in range(25)]
    exige(h[-1] < h[0] * .5, f"La red no aprende: la pérdida va de {h[0]:.2f} a {h[-1]:.2f}")
    exige((RAIZ / "modelos/neumonia.pt").exists(),
          "La red aprende. Ahora entrena con radiografías: uv run p4_radiografias.py")
    red.load_state_dict(torch.load(RAIZ / "modelos/neumonia.pt", map_location="cpu"))

def referencia(v):
    import numpy as np
    v = v - v.mean(0); d = np.diff(v, axis=0)
    return np.concatenate([abs(v).mean(0), np.sqrt((v * v).mean(0)), abs(d).sum(0),
                           (v[:-1] * v[1:] < 0).sum(0)])

def cap5():
    import numpy as np
    e = modulo("emg"); m = modulo("p5_emg")
    v = np.random.default_rng(1).normal(1900, [100, 30], (200, 2))
    c, r = np.asarray(e.caracteristicas(v)), referencia(v)
    exige(c.shape == (8,), f"caracteristicas debe dar 8 números, dio {c.shape}")
    for i, n in enumerate(["MAV", "RMS", "WL", "ZC"]):
        exige(np.allclose(c[2 * i:2 * i + 2], r[2 * i:2 * i + 2]),
              f"{n} está mal: esperaba {r[2*i:2*i+2].round(2)} y dio {c[2*i:2*i+2].round(2)}")
    s = np.random.default_rng(2).normal(size=(3000, 2)); f = np.asarray(e.en_ventanas(s))
    exige(f.shape == (57, 8), f"3000 muestras dan 57 ventanas de 8 números; dio {f.shape}")
    exige(np.allclose(f[1], referencia(s[50:250])), "La segunda ventana debe empezar en la muestra 50")
    X, y, rep = m.crear_datos()
    t, h = m.evaluar_con_trampa(m.crear_lda(), X, y), m.evaluar_honesto(m.crear_lda(), X, y, rep)
    exige(abs(h - .883) < .01, f"evaluar_honesto da {h:.1%} y debería rondar 88.3 %. ¿Separas por repetición?")
    exige((RAIZ / "modelos/emg_lda.joblib").exists(), "Todo bien. Ahora crea el modelo: uv run p5_emg.py")

def cap6():
    import numpy as np
    cap5()
    m = modulo("p6_entrenar")
    with tempfile.TemporaryDirectory() as t:
        for i, n in enumerate(["s1_r00_puno", "s1_r01_puno", "s2_r00_abrir"]):
            np.savetxt(f"{t}/{n}.csv", np.random.default_rng(i).integers(0, 4095, (400, 2)), fmt="%d", delimiter=",")
        X, y, g = m.cargar(t)
    exige(X.shape == (15, 8) and list(y).count("puno") == 10, "cargar() no arma bien X e y")
    exige(len(set(g)) == 3, "Cada grabación necesita su propio grupo: sesión + repetición")
    a = list((RAIZ / "datos").glob("s*_r*_*.csv")); s = {p.stem.split("_")[0] for p in a}
    exige(len(s) >= 2 and len(a) >= 80,
          f"El código está bien. Tienes {len(a)} grabaciones de {len(s)} sesión(es); faltan 80 de 2 sesiones")
    X, y, g = m.cargar(RAIZ / "datos")
    h = modulo("p5_emg").evaluar_honesto(modulo("p5_emg").crear_lda(), X, y, g)
    exige(h >= .85, f"Tu acierto honesto es {h:.1%}; la meta es 85 %. Mejora la señal, no el modelo")

def cap7():
    import numpy as np
    cap5()
    m, e, p5 = modulo("p7_exportar"), modulo("emg"), modulo("p5_emg")
    X, y, _ = p5.crear_datos(4); mod = p5.crear_lda().fit(X, y); W, b = m.pesos(mod)
    exige(np.allclose(X @ np.asarray(W).T + b, mod.decision_function(X)),
          "W*x + b no da los mismos puntajes que tu modelo de Python")
    exige(shutil.which("g++"), "Instala el compilador: sudo dnf install gcc-c++")
    with tempfile.TemporaryDirectory() as t:
        shutil.copy(RAIZ / "protesis/clasificador.h", t); m.escribir(mod, f"{t}/modelo.h")
        Path(t, "p.cpp").write_text('#include <cstdio>\n#include "clasificador.h"\nint main(){static float s[VENTANA][CANALES];'
            'for(;;){for(int i=0;i<VENTANA;i++)if(scanf("%f %f",&s[i][0],&s[i][1])!=2)return 0;puts(CLASES[clasificar(s)]);}}')
        r = subprocess.run(["g++", "-o", f"{t}/p", f"{t}/p.cpp"], capture_output=True, text=True)
        exige(r.returncode == 0, "clasificador.h no compila:\n" + r.stderr[:600])
        g = np.random.default_rng(5)
        V = [s[i:i + 200] for k in e.GESTOS for _ in range(4)
             for s in [np.round(e.simular(k, rng=g))] for i in range(0, 2801, 200)]
        txt = "\n".join(f"{a} {c}" for w in V for a, c in w)
        o = subprocess.run([f"{t}/p"], input=txt, capture_output=True, text=True, timeout=60).stdout.split()
    ok = sum(a == c for a, c in zip(o, mod.predict(np.array([referencia(w) for w in V]))))
    exige(len(o) == len(V) and ok >= .99 * len(V), f"C++ y Python coinciden solo en {ok} de {len(V)} ventanas")

def cap8():
    from streamlit.testing.v1 import AppTest
    cap5()
    import joblib
    p5 = modulo("p5_emg"); X, y, _ = p5.crear_datos()
    with tempfile.TemporaryDirectory() as t:      # usa un modelo simulado, no el tuyo
        for a in ("app.py", "emg.py"):
            shutil.copy(RAIZ / a, t)
        Path(t, "modelos").mkdir()
        joblib.dump(p5.crear_lda().fit(X, y), f"{t}/modelos/emg_lda.joblib")
        os.chdir(t)
        try:
            a = AppTest.from_file(f"{t}/app.py", default_timeout=90).run()
            exige(not a.exception, "La página se cae: " + (a.exception[0].message if a.exception else ""))
            exige(len(a.metric) == 1, "Muestra el gesto detectado con st.metric")
            exige(a.get("arrow_vega_lite_chart") or a.get("vega_lite_chart"),
                  "Dibuja la señal con st.line_chart")
            for g in ("reposo", "abrir"):
                a.selectbox[0].select(g).run()
                exige(a.metric[0].value == g, f"Al simular {g} tu página dice {a.metric[0].value}")
        finally:
            os.chdir(RAIZ)

# ---------------------------------------------------------------- entrenador
def leer():
    return json.loads(PROGRESO.read_text()) if PROGRESO.exists() else {}

def guardar(d):
    PROGRESO.write_text(json.dumps(d, indent=1))

def codigo(n):
    return f"ML{n}-" + hashlib.sha256(f"ml-con-las-manos|{n}".encode()).hexdigest()[:6].upper()

def huella(n):
    return hashlib.sha256(b"".join((RAIZ / a).read_bytes() for a in ARCHIVOS[n])).hexdigest()

def archivar(n, resultado):
    """Guarda una copia de este intento en intentos/, con su resultado."""
    carpeta = RAIZ / "intentos" / f"cap{n}" / datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    for a in ARCHIVOS[n]:
        (carpeta / a).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(RAIZ / a, carpeta / a)
    (carpeta / "resultado.txt").write_text(resultado + "\n")
    print("Intento guardado en", carpeta.relative_to(RAIZ))

def dar_solucion(n):
    todo = json.loads(zlib.decompress(base64.b64decode((RAIZ / ".soluciones").read_text())))
    for a in ARCHIVOS[n]:
        destino = RAIZ / "soluciones" / a
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(todo[a])
        print("Solución en", destino.relative_to(RAIZ))

def main():
    d = leer()
    if len(sys.argv) < 2:
        for n in REQUIERE:
            e = d.get(str(n), {})
            libre = all(d.get(str(r), {}).get("aprobado") for r in REQUIERE[n])
            print(f"Capítulo {n}: " + (f"APROBADO, {codigo(n)}" if e.get("aprobado") else
                  f"abierto, {len(e.get('intentos', []))} intentos" if libre else "bloqueado"))
        return
    if sys.argv[1] not in map(str, REQUIERE):
        return print(__doc__)
    n, accion = int(sys.argv[1]), (sys.argv[2] if len(sys.argv) > 2 else "revisar")
    e = d.setdefault(str(n), {"intentos": [], "pistas": 0, "aprobado": False})
    en_colab = os.environ.get("ML_COLAB") == "1"   # ahí el orden lo cuida la página
    faltan = [] if en_colab else [r for r in REQUIERE[n] if not d.get(str(r), {}).get("aprobado")]
    if faltan:
        return print(f"Bloqueado: primero aprueba el capítulo {faltan[0]}.")
    hechos = len(e["intentos"])
    if accion == "pista":
        if not hechos:
            return print("Primero intenta algo y ejecuta la revisión. Después pides pista.")
        if e["pistas"] >= min(hechos, len(PISTAS[n])):
            return print("No hay más pistas por ahora. Cambia tu código y revisa otra vez."
                         if e["pistas"] < len(PISTAS[n]) else "Ya viste todas las pistas.")
        print("Pista:", PISTAS[n][e["pistas"]]); e["pistas"] += 1
        return guardar(d)
    if accion == "solucion":
        if not e["aprobado"] and hechos < INTENTOS_MINIMOS:
            return print(f"Todavía no. Llevas {hechos} de {INTENTOS_MINIMOS} intentos con código distinto.")
        dar_solucion(n)
        if not e["aprobado"]:
            e["vista"] = date.today().isoformat(); guardar(d)
            print("Léela, ciérrala y mañana reescríbela de memoria. Hoy ya no puedes aprobar este capítulo.")
        return
    if e.get("vista") == date.today().isoformat():
        return print("Hoy viste la solución. Vuelve mañana y escríbela de memoria.")
    os.chdir(RAIZ)
    sys.path.insert(0, str(RAIZ)); warnings.filterwarnings("ignore")
    try:
        with contextlib.redirect_stderr(io.StringIO()):
            globals()[f"cap{n}"]()
    except Exception as x:
        if isinstance(x, (NotImplementedError, AssertionError)):
            motivo = str(x)
        else:
            t = [f for f in traceback.extract_tb(x.__traceback__) if Path(f.filename).name != "revisar.py"]
            donde = f" ({Path(t[-1].filename).name}, línea {t[-1].lineno})" if t else ""
            motivo = f"{type(x).__name__}: {x}{donde}"
        print("TODAVÍA NO:", motivo)
        if huella(n) not in e["intentos"]:
            e["intentos"].append(huella(n)); guardar(d)
            archivar(n, "TODAVÍA NO: " + motivo)
        print(f"Intentos distintos: {len(e['intentos'])}. ¿Atascado? uv run revisar.py {n} pista")
        return sys.exit(1)
    if not e["aprobado"]:
        archivar(n, "APROBADO")
    e["aprobado"] = True; guardar(d)
    print(f"El código pasa todas las pruebas.\n\n   CÓDIGO: {codigo(n)}\n\n"
          "Pégalo en la página, junto con tu respuesta de la bitácora.\n"
          f"Compara con mi versión: uv run revisar.py {n} solucion")

if __name__ == "__main__":
    main()
