# Prototipo vicinanza temporale: valori medi per tratto

Scala assoluta: 35 ms = 1, 1 s = 0 (logaritmica). Memoria 1.5 s. Media per tratto, saltando il primo secondo.


## A_ciclico_4_tracce

Eventi trovati: T1 38, T2 38, T3 38, T4 32

| tratto | coppia | attuale (inviluppi) | assoluta (proposta) | relativa (variante) |
|---|---|---|---|---|
| tutto | T1-T2 | 0.90 | 1.00 | 1.00 |
| tutto | T1-T3 | 0.36 | 0.41 | 0.00 |
| tutto | T1-T4 | 0.48 | 0.58 | 0.44 |
| tutto | T2-T3 | 0.40 | 0.42 | 0.02 |
| tutto | T2-T4 | 0.48 | 0.58 | 0.43 |
| tutto | T3-T4 | 0.53 | 0.62 | 0.51 |

## B_acusmatico_libero

Eventi trovati: A 34, B 28

| tratto | coppia | attuale (inviluppi) | assoluta (proposta) | relativa (variante) |
|---|---|---|---|---|
| B risponde dopo 40-80 ms | A-B | 0.79 | 0.84 | 0.92 |
| B risponde dopo 350-500 ms | A-B | 0.48 | 0.26 | 0.40 |
| B indipendente | A-B | 0.60 | 0.28 | 0.37 |

## C_miniatura_R2

Eventi trovati: 8,0 239, 8,1 242

| tratto | coppia | attuale (inviluppi) | assoluta (proposta) | relativa (variante) |
|---|---|---|---|---|
| tutto | 8,0-8,1 | 0.49 | 0.96 | 0.77 |
| alternati (attorno a 5 s) | 8,0-8,1 | 0.42 | 0.88 | 0.35 |
| insieme (attorno a 10 s) | 8,0-8,1 | 0.86 | 1.00 | 1.00 |
