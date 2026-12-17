<p align="center"><img src="assets/demo.gif" alt="ARA 1078 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1078 logo" width="120"></p>

# ARA 1078 — Guardião de Pontes

**Corrosão, fissuras, sobrecarga e risco de enchente por ponte — com prioridade de inspeção, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1078/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1078 protege contra riscos em pontes a partir de notas que você fornece (0-10): corrosão, fissuras, sobrecarga e exposição a enchente viram risco geral ponderado, nível baixo / moderado / alto / crítico, fator dominante, prazo de inspeção e plano de prevenção, ordenados por prioridade.

- Matriz de risco estrutural (4 fatores) da ponte selecionada
- Ranking clicável de prioridade de inspeção com prazos
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código

## Interface

![ARA 1078](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python, standard library only)

```bash
./bin/ara1078 demo
./bin/ara1078 assess exemplo/pontes.json
./bin/ara1078 grafico assets/grafico.svg
./bin/ara1078 serve   # http://127.0.0.1:10780
make check
```

## Demo determinística

```text
ARA 1078 — Bridge Guardian (demo, 2026-12-17)
- Ponte Aurora       overall  8.02 critical corrosion 8.5 cracks 7.9 overload 9.0 flood 6.5 -> inspect in 0d: close_and_inspect, restrict_loads, load_test
- Ponte do Porto     overall  6.94 high     corrosion 5.8 cracks 6.6 overload 8.4 flood 7.7 -> inspect in 30d: restrict_loads, load_test
- Ponte Serra Azul   overall  6.25 high     corrosion 7.4 cracks 8.1 overload 4.2 flood 3.8 -> inspect in 30d: seal_cracks, load_test
- Ponte do Farol     overall  5.90 high     corrosion 6.2 cracks 5.4 overload 7.1 flood 5.0 -> inspect in 30d: restrict_loads, load_test
- Ponte Jardim       overall  2.19 low      corrosion 2.1 cracks 1.6 overload 3.0 flood 2.4 -> inspect in 365d: routine_inspection, drainage
5 bridges · mean overall 5.86 · 1 critical · worst Ponte Aurora
```

## Exemplo de entrada

See [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1078","porta":10780}` |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/assess` | avaliar `{"bridges":[...]}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Organizador local de prevenção a partir de notas que você fornece. **Não** substitui inspeção estrutural por engenheiros qualificados nem programas oficiais de segurança de pontes, e seus pesos são ilustrativos. Se suspeitar de risco real, contate o órgão responsável.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
