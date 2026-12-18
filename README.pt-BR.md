<p align="center"><img src="assets/demo.gif" alt="ARA 1626 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1626 logo" width="120"></p>

# ARA 1626 — Caderno do Cérebro e dos Sentidos

**Regiões do cérebro e sentidos, praticados como um instrumento.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1626/actions/workflows/ci.yml/badge.svg)

## O que faz

ARA 1626 registra a prática por região do cérebro e sentido: força, sessões e minutos por sessão, tempo total de prática, sentido mais fraco e classes de equilíbrio.

- brain lobe map — dark premium dashboard, glass cards, neon accent #fbbf24
- Inputs: Força, Sessões, Minutos por sessão
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interface

![ARA 1626](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1626 demo
./bin/ara1626 review exemplo/exemplo.json
./bin/ara1626 grafico assets/grafico.svg
./bin/ara1626 serve   # http://127.0.0.1:16260
make check
```

## Demo determinística

```text
ARA 1626 — Caderno do Cérebro e dos Sentidos (demo, 2026-12-18)
- Occipital lobe         80.00       afiado
- Temporal lobe          70.00       aquecendo
- Parietal lobe          60.00       aquecendo
- Insula                 40.00       precisa praticar
- Olfactory bulb         50.00       precisa praticar
- Cerebellum             90.00       afiado
6 registros · média 65.00 · maior Cerebellum · menor Insula
```

## Exemplo de entrada

[`exemplo/exemplo.json`](exemplo/exemplo.json) — Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1626","porta":16260}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/review` | analyze `{"items":[...]}` |

## Testes

```bash
make check
```

## Privacidade

Roda só em 127.0.0.1; seus dados nunca saem desta máquina. Sem telemetria, sem CDN, sem contas.

## Limites honestos

Apenas caderno de aprendizado — não avalia saúde e não substitui um profissional de saúde.

MIT · Copyright (c) 2026 allyxzs
