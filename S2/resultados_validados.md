# Reporte de resultados validados — Sumativa 2 (Grupo 9, MCDI501)

Base: `data/ckd_raw.csv` (UCI id 336, n = 400), SHA-256 `35b9acfe7a600abc32b0cba139351c5a34d203cf8f0dbc20c275a8cd9e53a594`. Limpieza idéntica a la S1. Semilla maestra 2026; B = 10.000; Monte Carlo ≥ 10.000 iteraciones.
Generado por `sumativa2_remuestreo.ipynb`; tablas completas en `tables/`.

## 1. Parámetros robustos (punto de partida para la S3)
| Parámetro | Estimación | IC clásico (S1) | IC bootstrap BCa | Veredicto |
|---|---|---|---|---|
| Hemoglobina, media (g/dL) | 12,53 | [12,22; 12,83] | [12,22; 12,82] | Robusto |
| Hematocrito, media (%) | 38,88 | [37,91; 39,86] | [37,88; 39,82] | Robusto |
| Edad, media (años) | 51,48 | [49,78; 53,19] | [49,75; 53,19] | Robusto |
| Proporción ckd | 0,625 | [0,578; 0,672] | [0,578; 0,670] | Robusto |
| Hemoglobina ckd, media | 10,65 | [10,35; 10,95] | [10,34; 10,93] | Robusto |
| Hemoglobina notckd, media | 15,19 | [14,98; 15,40] | [14,98; 15,40] | Robusto |
| Diferencia de hemoglobina (ckd − notckd) | -4,54 | [-4,91; -4,17] | [-4,91; -4,18] | Robusto |
| Creatinina sérica, media (mg/dL) [caso de estrés] | 3,07 | [2,50; 3,65] | [2,63; 3,88] | Cautela |

Diferencia de hemoglobina ckd − notckd = -4,54 g/dL; permutación: 0 de 10.000 permutaciones igualan |d| (p = 1/10.001, reportar p < 0,0001); Welch (S1) coincide en la decisión.

## 2. Correlaciones estables (Spearman, bootstrap de pares)
| Par | n | ρ | IC percentil | ¿Incluye 0? |
|---|---|---|---|---|
| hemo–pcv | 327 | 0,868 | [0,821; 0,903] | no |
| hemo–rbcc | 265 | 0,777 | [0,706; 0,831] | no |
| pcv–rbcc | 265 | 0,764 | [0,693; 0,822] | no |
| sc–hemo | 337 | -0,726 | [-0,772; -0,671] | no |
| bu–sc | 380 | 0,703 | [0,634; 0,763] | no |

Todas son robustas en signo y magnitud. hemo, pcv y rbcc son redundantes entre sí (VIF 5.04 / 4.96 / 3.05; n = 264).

## 3. Observaciones influyentes (jackknife)
Quitar una observación mueve la media de hemoglobina como máximo 0,027 g/dL y la diferencia entre grupos como máximo 0,037 g/dL. Las más influyentes (fila de la base limpia; valor; cambio):
- hemo: fila 249, valor 3,1, cambio 0,027
- hemo: fila 73, valor 4,8, cambio 0,022
- hemo: fila 193, valor 5,5, cambio 0,020
- pcv: fila 249, valor 9,0, cambio 0,091
- pcv: fila 73, valor 14,0, cambio 0,076
- pcv: fila 193, valor 15,0, cambio 0,073
- sc (extra): fila 21, valor 76,0, cambio -0,191
- sc (extra): fila 148, valor 48,1, cambio -0,118
- sc (extra): fila 61, valor 32,0, cambio -0,076

## 4. Simulación Monte Carlo (escenario de tamizaje, parámetros de la S1)
Corte de Youden c = 13.2 g/dL; cohortes de 200; 10.000 iteraciones (y 100.000 para convergencia). Sensibilidad 0,878, especificidad 0,940, VPP 0,960; falsos negativos por cohorte 15,2 (p2,5–p97,5: 8–23). Con la incertidumbre de los parámetros de la S1, la sensibilidad queda en [0,837; 0,910].

## 5. Conclusiones confiables vs. con cautela
- **Confiable** — Diferencia de hemoglobina ckd vs notckd: IC bootstrap, permutación, jackknife, sin atípicos.
- **Confiable** — Medias de hemoglobina, hematocrito, edad y proporción ckd: Bootstrap percentil/BCa coincide con la S1.
- **Confiable (con redundancia)** — Correlaciones hemo–pcv–rbcc, sc–hemo, bu–sc: IC bootstrap lejos de 0; jackknife estrecho.
- **Confiable como ilustración condicionada** — Regla de tamizaje con hemoglobina < 13,2 (Monte Carlo): Sens. ≈ 0,88, espec. ≈ 0,94; estable ante forma de la distribución y IC de la S1.
- **Cautela: no extrapolar** — Valor predictivo positivo (0,96): Depende de la prevalencia de la muestra (62,5 %).
- **Cautela: usar mediana o log** — Cualquier inferencia sobre la media de creatinina: Asimetría 7,5; 1 observación mueve la media 0,19.
- **Cautela: definir imputación** — Análisis de casos completos (157/400): Proporción ckd cae de 62,5 % a 26,8 %.
- **Cautela: elegir una variable** — Uso simultáneo de hemo, pcv y rbcc como predictores: VIF 5,04 / 4,96 / 3,05; ρ ≥ 0,76.

## 6. Recomendaciones metodológicas para la S3
1. **Variable de hemoglobina:** conservar una sola entre hemo y pcv (VIF ≈ 5, ρ = 0,88); hemo tiene menos faltantes (18,4 % vs 26,8 % en ckd). rbcc: 49,6 % de faltantes en ckd; excluirla o usarla con indicador de falta.
2. **Imputación:** el faltante se concentra en ckd (rbcc 49,6 %, wbcc 39,6 %, pot 34,0 %, sod 33,2 %); el análisis de casos completos (157/400) cambia la composición (ckd 62,5 % → 26,8 %). Imputar **dentro de cada pliegue de validación** y **sin usar la clase** (fuga de información); agregar indicadores de falta y comparar contra casos completos. La imputación por mediana global encoge la diferencia de hemoglobina (−4,07 vs −4,54).
3. **Creatinina y otras variables asimétricas:** resumir con mediana o log; no usar la media ni su IC t.
4. **Inferencia:** preferir IC bootstrap (BCa) y pruebas de permutación cuando haya asimetría o faltantes desiguales; reportar *p* de permutación como 1/(B+1) cuando ninguna permutación iguala lo observado.
5. **Escenarios y simulación:** fijar semilla por experimento; no extrapolar el VPP a prevalencias distintas de la muestra (62,5 %); validar cualquier corte con datos independientes.
