<p align="center"><img src="assets/demo.gif" alt="ARA 1078 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1078 logo" width="120"></p>

# ARA 1078 — Guardián de Puentes

**Corrosión, grietas, sobrecarga y riesgo de inundación por puente — con prioridad de inspección, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1078/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1078 protege contra riesgos en puentes desde notas que aportas (0-10): corrosión, grietas, sobrecarga y exposición a inundación se convierten en riesgo general ponderado, nivel bajo / moderado / alto / crítico, factor dominante, plazo de inspección y plan de prevención, ordenados por prioridad.

- Matriz de riesgo estructural (4 factores) del puente seleccionado
- Ranking clicable de prioridad de inspección con plazos
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1078](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python, standard library only)

```bash
./bin/ara1078 demo
./bin/ara1078 assess exemplo/pontes.json
./bin/ara1078 grafico assets/grafico.svg
./bin/ara1078 serve   # http://127.0.0.1:10780
make check
```

## Demo determinista

```text
ARA 1078 — Bridge Guardian (demo, 2026-12-17)
- Ponte Aurora       overall  8.02 critical corrosion 8.5 cracks 7.9 overload 9.0 flood 6.5 -> inspect in 0d: close_and_inspect, restrict_loads, load_test
- Ponte do Porto     overall  6.94 high     corrosion 5.8 cracks 6.6 overload 8.4 flood 7.7 -> inspect in 30d: restrict_loads, load_test
- Ponte Serra Azul   overall  6.25 high     corrosion 7.4 cracks 8.1 overload 4.2 flood 3.8 -> inspect in 30d: seal_cracks, load_test
- Ponte do Farol     overall  5.90 high     corrosion 6.2 cracks 5.4 overload 7.1 flood 5.0 -> inspect in 30d: restrict_loads, load_test
- Ponte Jardim       overall  2.19 low      corrosion 2.1 cracks 1.6 overload 3.0 flood 2.4 -> inspect in 365d: routine_inspection, drainage
5 bridges · mean overall 5.86 · 1 critical · worst Ponte Aurora
```

## Ejemplo de entrada

See [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1078","porta":10780}` |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/assess` | evaluar `{"bridges":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Organizador local de prevención desde notas que aportas. **No** sustituye la inspección estructural por ingenieros calificados ni los programas oficiales de seguridad de puentes, y sus pesos son ilustrativos. Si sospechas un riesgo real, contacta al organismo responsable.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
