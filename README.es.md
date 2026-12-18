<p align="center"><img src="assets/demo.gif" alt="ARA 1626 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1626 logo" width="120"></p>

# ARA 1626 — Cuaderno del Cerebro y los Sentidos

**Regiones del cerebro y sentidos, practicados como un instrumento.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1626/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1626 registra la práctica por región del cerebro y sentido: fuerza, sesiones y minutos por sesión, tiempo total de práctica, sentido más débil y clases de equilibrio.

- brain lobe map — dark premium dashboard, glass cards, neon accent #fbbf24
- Inputs: Fuerza, Sesiones, Minutos por sesión
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interfaz

![ARA 1626](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1626 demo
./bin/ara1626 review exemplo/exemplo.json
./bin/ara1626 grafico assets/grafico.svg
./bin/ara1626 serve   # http://127.0.0.1:16260
make check
```

## Demo determinista

```text
ARA 1626 — Cuaderno del Cerebro y los Sentidos (demo, 2026-12-18)
- Occipital lobe         80.00       afilado
- Temporal lobe          70.00       calentando
- Parietal lobe          60.00       calentando
- Insula                 40.00       necesita práctica
- Olfactory bulb         50.00       necesita práctica
- Cerebellum             90.00       afilado
6 registros · promedio 65.00 · mayor Cerebellum · menor Insula
```

## Ejemplo de entrada

[`exemplo/exemplo.json`](exemplo/exemplo.json) — Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1626","porta":16260}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/review` | analyze `{"items":[...]}` |

## Pruebas

```bash
make check
```

## Privacidad

Se ejecuta solo en 127.0.0.1; tus datos nunca salen de esta máquina. Sin telemetría, sin CDN, sin cuentas.

## Límites honestos

Solo cuaderno de aprendizaje — no evalúa la salud ni sustituye a un profesional de salud.

MIT · Copyright (c) 2026 allyxzs
