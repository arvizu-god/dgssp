# Resumen del proyecto: fases y resultados (al 2026-11-08)

Un solo lugar para ver qué se hizo en cada fase y qué salió. Es un índice: cada
fila apunta a la nota que tiene el detalle. Las cifras vienen de esas notas y de
`paper/data/`; si una cifra de aquí no coincide con su nota, manda la nota.

**El proyecto.** Búsqueda de Grover con oráculo de Draper para Subset Sum (con
ítems negativos), en hardware IBM heavy-hex, con mitigación ZNE. Paper A, para
Quantum Information Processing.

## 1. Línea de tiempo

| Fase | Fechas | Qué se hizo | Commits clave | Nota de detalle |
|---|---|---|---|---|
| Librería | 2025-12 → 2026-07 | Paquete `dgssp`: codificación con offset, solver Draper–Grover, runner por lotes, tests, CI | `243a3fc` … `0c75c76` | `docs/modules/*.md` |
| WP0 | — | Plan congelado: contribuciones C1–C3 | — | `paper_outline.md` §1.1 |
| WP1 | antes de 2026-09-06 | Espacio de trabajo `paper/`, procedencia (`_common.py`), entorno fijado, estilo de gráficas | — | `status_after_wp3.md` |
| WP2 (C1) | 2026-09-06 | Modelo de recursos: fórmulas cerradas + conteos medidos | `36e12e0` | `resource_model.md` |
| WP3 | 2026-09-14 | Familia congelada de 463 instancias, subconjunto de 10 para hardware, barrido de iteraciones | `1857404` | `instance_family.md`, `status_after_wp3.md` |
| WP4 | 2026-09-16 → 20 | Plegado parcial (λ real), estimadores escalar y puntual, banderas resolved/identifiable, Mitiq reconstruido, un solo job | `e6745a9` … `4109f9a` | `status_after_wp4.md` |
| WP5 | 2026-09-20 → 10-14 | Campaña de simulación en Google Cloud: 2055 registros, reproducida bit a bit | `21d0075`, `e8e8b13`, `4c66d9e` | `status_after_wp5.md`, `sim_results.md` |
| WP6 | 2026-10-25 → 28 | Hardware: job 1 (de referencia) y job 2 (grid suave) en ibm_fez; ajuste de α | `3c9cad9`, `09b9c46`, `39653eb` | `status_after_wp6.md` |
| WP7 + pasos 2–5 | 2026-10-27 → 29 | Revisión de afirmaciones, teoría de ZNE, robustez de α, recorte de valores reportados | `9dc971c`, `115bd42`, `21aa6b5`, `1bbd240`, `4028081` | `hw_review_wp7.md`, `zne_theory.md`, `alpha_robustness.md`, `hw_results.md` |
| Pasos 6–7 | 2026-10-29 → 30 | Job 3 pre-registrado y su scorecard | `198346d`, `77f5cde`, `89e8ac4` | `hw_results.md` §9, `data/scorecard_2026-10-29.md` |
| Escritura, sesión 0 | 2026-11-03 | Esqueleto LaTeX, macros de números, guía de estilo, DOIs de Zenodo, decisiones D1–D7 | `8860cf2`, `fa44d1b`, `7dc4242` | `status_after_s0.md`, `writing_scaffold.md`, `style.md` |
| Escritura, sesión 1 | en curso | Methods y apéndice | sin commit | `prompt_s1_methods.md` |

## 2. Resultados por fase

### WP2 — Modelo de recursos (C1)

- Fórmulas cerradas por iteración: `#CP = 2b(b−1) + 2·n₊·b`. Exactas en
  **144 de 144** circuitos.
- Ruteo heavy-hex: **1.25–2.08×** (mediana **1.64×**).
- Los ítems negativos cuestan **cero** compuertas de 2 qubits (solo 2b fases).
  Lo caro es el bit de guarda (29–168 compuertas 2Q).
- Con el límite medido en hardware, solo caben (n, b) = (2,3), (2,4), (3,3) a una
  iteración.

### WP3 — Instancias

- **463 instancias** congeladas (semilla 20261020): familia P (n = 2–6) y
  familia S (n = 3–5, con ítems negativos). Clases M = 0, 1, 2, 3+.
- Subconjunto de **10** para hardware: la instancia menos profunda de cada celda
  n × M, más una instancia "borde".
- Regla fijada: la supervivencia se calcula solo con compuertas físicas (las
  `rz` virtuales no cuentan).

### WP4 — Método de ZNE (simulación sintética)

| Hallazgo | Cifra |
|---|---|
| Los ajustes polinomiales tienen sesgo por construcción | lineal recupera 41 % de la señal, Richardson 67 % (S = 0.40) |
| Exponencial con asíntota conocida, sin sesgo donde se identifica | sesgo mediano −0.001 a +0.005, cobertura 0.93–0.96 |
| Grid impar [1,3,5] falla a n = 4 | identificable 15.5 %, resuelto 1 % |
| Grid planeado [1, 1.5, 2] | identificable 100 %, resuelto 98 % |
| ZNE puntual empeora M = 0 | D_TV 0.025 → hasta 0.239; el simplex no lo arregla |

### WP5 — Campaña de simulación

- **2055 registros**, 10.1 h en una VM de Google Cloud, un commit (`21d0075`),
  verificación PASS.
- **Reproducibilidad:** una segunda corrida desde cero reprodujo bit a bit los
  **31.3 millones** de disparos de los 1752 registros en común.
- Fracción resuelta (regla v2, solo instancias con señal): planeado **0.547**,
  impar **0.121**, impar7 **0.100**. A n ≥ 5 ambos grids colapsan.
- M = 0: el ZNE puntual lleva D_TV de 0.023 a 0.86 (clip) y 0.94 (simplex).

### WP6 — Hardware (ibm_fez, Heron r2)

| Job | Fecha | Circuitos × disparos | QPU | Para qué |
|---|---|---|---|---|
| 1 (referencia) | 2026-10-26 | 47 × 4096 | 75 s | 10 instancias, grid impar, barrido, deriva |
| 2 | 2026-10-28 | 14 × 12 288 | 51 s | grid suave λ ∈ {1, 1.25, 1.5} |
| 3 (pre-registrado) | 2026-10-30 | 24 × 12 288 | 87 s | prueba de α en un tercer día |

Total con la sonda: **220 s** de QPU.

Señal conservada a λ = 1 (1 = perfecto, 0 = adivinar al azar):

| Instancia | 2Q | Modelo de calibración | Hardware |
|---|---|---|---|
| P-n2-M1-11 | 71 | 0.79 | **0.47** |
| P-n3-M2-17 | 194 | 0.58 | **0.14** |
| P-n3-M1-17 | 212 | 0.54 | **0.16** |
| P-n4-M1-10 | 749 | 0.10 | **0.02** |

- El dispositivo es unas **3 veces más ruidoso** por compuerta que lo que dice su
  calibración: **α̂ = 3.18** [3.07, 3.35]. Un solo α explica circuitos plegados y
  sin plegar. El exceso lo cargan las CZ (solo CZ: α̂ = 4.1).
- El algoritmo funciona a n = 2, es marginal a n = 3 y a n = 4 se detecta pero no
  sirve para buscar.
- ZNE con grid impar: resuelve solo n = 2 (0.60 → **0.95**, ideal 1.00).
  Con grid suave (job 2): resuelve también n = 3, M = 1 (0.82 y 0.73; ideales
  0.945 y 0.781).
- Donde nuestro estimador se niega a extrapolar, Mitiq da **3.547** (una
  probabilidad mayor que 1). El filtro de identificabilidad evita respuestas
  seguras y falsas.
- Sin deriva dentro de los jobs. La patología M = 0 se repite en hardware.
  Menos iteraciones que el óptimo dan mejor resultado.

### Pasos 2–5 (después de WP7)

- **Paso 2:** notas corregidas contra los datos; `check_claims.py`:
  **106 afirmaciones, 0 discrepancias**.
- **Paso 3:** propagación de error del ZNE exponencial y regla para elegir el
  grid (`zne_theory.md`).
- **Paso 4:** robustez de α (qué errores, profundidad, día a día). La frase "los
  circuitos profundos conservan más señal" no se sostiene para el modelo escalado.
- **Paso 5:** valores ZNE reportados recortados a [P_uniform, 1]
  (`REPORT_BOUNDS = "clip"`); los registros no cambian.

### Pasos 6–7 — Job 3 pre-registrado

Pre-registro en el commit `198346d` (04:48 UTC) antes de crear el job
(04:59 UTC). Sin desviaciones.

| Pregunta | Veredicto |
|---|---|
| Q1: ¿α̂ se sostiene un tercer día? | **No.** Ajustados RMS 0.046; fuera de muestra RMS 0.212 |
| Q3: ¿el grid solo decide? | **Sí.** Mismo circuito y job: impar no resuelve, suave sí |
| Q4: ¿la fórmula de error predice? | **Sí.** Razón bootstrap/fórmula 1.01–1.04 |
| Q6: ¿α por circuito es reproducible? | **No.** χ²/dof 8.04 |
| Q7: ¿P-n3-M2-17 falla por layout o por día? | Por layout: L2 al azar, L1 bien |
| Q8: ¿el grid suave llega a n = 4? | **No** |

- **"Resuelto" no es "correcto":** 2 de 4 intervalos resueltos no contienen el
  ideal.
- Post hoc (se reporta así, sin otro job): todos los circuitos peor que lo
  predicho usan los qubits 90–92.

## 3. Las tres contribuciones, como quedaron

1. **Modelo de recursos (C1):** conteos exactos, costo heavy-hex ×1.64, ítems
   negativos sin costo 2Q, mapa de qué cabe en hardware.
2. **Mapa de fallas en hardware y alcance de un modelo de ruido escalado:**
   describe bien un día, se traslada solo a medias, y no ve fallas que la
   calibración no muestra (prueba pre-registrada).
3. **Cuándo confiar en ZNE para un algoritmo de muestreo:** estimador escalar +
   filtro de resolución; el grid decide si se puede extrapolar; el ZNE puntual
   falla, peor en instancias sin solución.

## 4. Estado actual y lo que sigue

- Evidencia cerrada. Archivo en Zenodo: DOI de versión 10.5281/zenodo.23933951,
  DOI concepto 10.5281/zenodo.23933950.
- Manuscrito: Springer Nature `sn-jnl`, 643 macros automáticas + 76 manuales.
- Sesión 1 (Methods) en curso: cambios en `methods.tex`, `appendix.tex`,
  `make_numbers.py` y las macros, aún sin commit.
- Pendientes abiertos: lista en `status_after_s0.md` §4 (declaración de uso de
  IA, conflictos de notación, Tabla 1, citas sin DOI, ORCID y afiliación).
- Plan de escritura: 9 sesiones (`writing_scaffold.md`).
