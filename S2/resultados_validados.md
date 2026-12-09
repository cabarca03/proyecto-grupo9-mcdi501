# Reporte de resultados validados — Sumativa 2 (Grupo 9, MCDI501)

Base: `data/ckd_raw.csv` (UCI id 336, n = 400), SHA-256 `b2a110ee4fe787629ab726d427fc91783f6e42857bf75a646810bceb5989ee10`. Semilla 2026; B = 10.000; Monte Carlo ≥ 10.000 iteraciones.

## Resultados validados

| Sección | Resultado | Estimación | Referencia clásica | Remuestreo / simulación | Estado |
|---|---|---|---|---|---|
| 1 Bootstrap | Hemoglobina, media (g/dL) | 12.526 | [12,22; 12,83] | [12,21; 12,83] [12,22; 12,82] | Robusto |
| 1 Bootstrap | Hematocrito, media (%) | 38.884 | [37,91; 39,86] | [37,93; 39,86] [37,88; 39,82] | Robusto |
| 1 Bootstrap | Edad, media (años) | 51.483 | [49,78; 53,19] | [49,82; 53,18] [49,75; 53,19] | Robusto |
| 1 Bootstrap | Proporción ckd | 0.625 | [0,578; 0,672] | [0,578; 0,672] [0,578; 0,670] | Robusto |
| 1 Bootstrap | Hemoglobina ckd, media | 10.648 | [10,35; 10,95] | [10,34; 10,94] [10,34; 10,93] | Robusto |
| 1 Bootstrap | Hemoglobina notckd, media | 15.188 | [14,98; 15,40] | [14,98; 15,40] [14,98; 15,40] | Robusto |
| 1 Bootstrap | Diferencia de hemoglobina (ckd − notckd) | -4.541 | [-4,91; -4,17] | [-4,91; -4,17] [-4,91; -4,18] | Robusto |
| 1 Bootstrap | Creatinina, media (mg/dL) [estrés] | 3.072 | [2,50; 3,65] | [2,56; 3,71] [2,63; 3,88] | Cautela |
| 1 Bootstrap | Glucosa, media (mg/dL) [estrés] | 148.037 | [139,77; 156,30] | [140,07; 156,53] [140,49; 157,09] | Cautela |
| 2 Permutación | Diferencia de hemoglobina: p de permutación | -4.541 | Welch p = 3.6e-76 | p = 0.00010 (0 de 10.000)  | Robusto |
| 2 Permutación | sc: diferencia de medianas ckd − notckd | 1.35 | Mann-Whitney p = 6.6e-44 | p = 0.00010 (0 de 10.000)  | Robusto |
| 2 Permutación | bgr: diferencia de medianas ckd − notckd | 36.0 | Mann-Whitney p = 2.3e-15 | p = 0.00010 (0 de 10.000)  | Robusto |
| 3 Correlaciones | Spearman hemo–pcv (n = 327) | 0.868 | [0,836; 0,894] | [0,821; 0,903] [0,821; 0,903] | Robusto |
| 3 Correlaciones | Spearman hemo–rbcc (n = 265) | 0.777 | [0,721; 0,823] | [0,706; 0,831] [0,705; 0,831] | Robusto |
| 3 Correlaciones | Spearman pcv–rbcc (n = 265) | 0.764 | [0,705; 0,813] | [0,693; 0,822] [0,693; 0,823] | Robusto |
| 3 Correlaciones | Spearman sc–hemo (n = 337) | -0.726 | [-0,776; -0,668] | [-0,772; -0,671] [-0,773; -0,672] | Robusto |
| 3 Correlaciones | Spearman bu–sc (n = 380) | 0.703 | [0,645; 0,753] | [0,634; 0,763] [0,633; 0,763] | Robusto |
| 3 Correlaciones | Spearman bgr–sc (n = 351) | 0.359 | [0,259; 0,452] | [0,261; 0,452] [0,259; 0,450] | Robusto |
| 4 Monte Carlo | Regla hemo < 13.2: sens | 0.878 | analítico 0.878 | [0,818; 0,933] entre cohortes [0,837; 0,910] parámetros S1 | Robusto |
| 4 Monte Carlo | Regla hemo < 13.2: spec | 0.94 | analítico 0.940 | [0,880; 0,987] entre cohortes [0,905; 0,964] parámetros S1 | Robusto |
| 4 Monte Carlo | Regla hemo < 13.2: vpp | 0.96 | analítico 0.961 | [0,920; 0,991] entre cohortes [0,936; 0,977] parámetros S1 | Cautela |

## Observaciones influyentes (jackknife)
- hemo: fila 249, valor 3,1, cambio en la media 0,027
- hemo: fila 73, valor 4,8, cambio en la media 0,022
- hemo: fila 193, valor 5,5, cambio en la media 0,020
- pcv: fila 249, valor 9,0, cambio en la media 0,091
- pcv: fila 73, valor 14,0, cambio en la media 0,076
- pcv: fila 193, valor 15,0, cambio en la media 0,073
- sc (extra): fila 21, valor 76,0, cambio en la media -0,191
- sc (extra): fila 148, valor 48,1, cambio en la media -0,118
- sc (extra): fila 61, valor 32,0, cambio en la media -0,076
- bgr (extra): fila 10, valor 490,0, cambio en la media -0,963
- bgr (extra): fila 225, valor 490,0, cambio en la media -0,963
- bgr (extra): fila 244, valor 463,0, cambio en la media -0,887

## Colinealidad
VIF hemo / pcv / rbcc = 5.04 / 4.96 / 3.05 (n = 264).

## Recomendaciones para S3
1. Conservar una sola variable entre hemo y pcv; excluir rbcc o usarla con indicador de falta.
2. Imputar dentro de cada pliegue de validación y sin usar la clase; comparar con casos completos.
3. Resumir creatinina y glucosa con mediana o log; comparar grupos por medianas.
4. Preferir IC BCa y pruebas de permutación ante asimetría; reportar p < 0,0001 cuando ninguna permutación iguala lo observado.
5. No extrapolar el VPP a prevalencias distintas de la muestral; validar cualquier corte con datos independientes.
