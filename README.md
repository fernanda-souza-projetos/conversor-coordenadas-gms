# Conversor de Coordenadas GMS ↔ Decimal

Projeto de estudo em Python que converte coordenadas geográficas entre
**GMS** (graus, minutos e segundos) e **graus decimais**, nos dois sentidos.

## Por que isso importa em projetos rodoviários?

Em infraestrutura, a posição de tudo importa: eixo da via, pontos de
topografia, bueiros, placas de sinalização, obras de arte especiais.
E os formatos se misturam o tempo todo:

- Levantamento topográfico e memorial descritivo: **GMS** — `23° 32' 51" S`
- Google Maps, QGIS, GPS e banco de dados: **decimal** — `-23.5475`

Converter na mão, ponto a ponto, é receita para erro — principalmente
erro de sinal (Sul e Oeste são negativos). Este conversor resolve isso
com duas funções pequenas e reutilizáveis.

## Como usar

```python
from conversor_coordenadas import gms_para_decimal, decimal_para_gms

# GMS -> decimal (centro de São Paulo/SP)
lat = gms_para_decimal(23, 32, 51, "S")   # -23.5475
lon = gms_para_decimal(46, 38, 10, "W")   # -46.636111

# Decimal -> GMS
decimal_para_gms(-23.5475, "lat")         # (23, 32, 51.0, "S")
decimal_para_gms(-46.636111, "lon")       # (46, 38, 10.0, "W")
```

Rodando o arquivo direto, ele mostra o exemplo completo:

```bash
python conversor_coordenadas.py
```

## A conta

```
decimal = graus + minutos/60 + segundos/3600
```

Com sinal negativo para Sul (S) e Oeste (W/O).

## Testes

```bash
python -m pytest test_conversor.py
```

## Sobre

Projeto de estudo de [Fernanda Souza](https://github.com/fernanda-souza-projetos),
técnica em Edificações em transição para projetos de infraestrutura e
rodovias, conectando a área com automação em Excel e Python.
Valores ilustrativos; confira sempre a coordenada antes de usar em projeto.
