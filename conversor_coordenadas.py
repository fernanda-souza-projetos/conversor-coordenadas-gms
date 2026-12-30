"""Conversor de coordenadas geográficas: GMS <-> graus decimais.

Projeto de estudo de Fernanda Souza — projetos de infraestrutura,
rodovias e automação.

GMS = graus, minutos e segundos (ex.: 23° 32' 51" S), formato comum
em levantamentos topográficos, memoriais descritivos e pranchas.
Graus decimais (ex.: -23.5475) é o formato usado por Google Maps,
QGIS, GPS e bancos de dados.

Regra de sinal: Sul (S) e Oeste (W/O) são negativos;
Norte (N) e Leste (E/L) são positivos.
"""


def gms_para_decimal(graus, minutos, segundos, hemisferio="N"):
    """Converte GMS para graus decimais.

    Exemplo: gms_para_decimal(23, 32, 51, "S") -> -23.5475
    """
    if not (0 <= minutos < 60):
        raise ValueError("Minutos devem estar entre 0 e 59.")
    if not (0 <= segundos < 60):
        raise ValueError("Segundos devem estar entre 0 e 59.999...")

    decimal = abs(graus) + minutos / 60 + segundos / 3600

    hemisferio = hemisferio.strip().upper()
    if hemisferio in ("S", "W", "O"):  # Sul, Oeste
        decimal = -decimal
    elif hemisferio not in ("N", "E", "L"):  # Norte, Leste
        raise ValueError("Hemisfério deve ser N, S, E/L ou W/O.")

    return round(decimal, 6)


def decimal_para_gms(decimal, tipo="lat"):
    """Converte graus decimais para GMS.

    tipo: "lat" (latitude, N/S) ou "lon" (longitude, E/W).
    Exemplo: decimal_para_gms(-23.5475, "lat") -> (23, 32, 51.0, "S")
    """
    if tipo == "lat":
        hemisferio = "S" if decimal < 0 else "N"
    elif tipo == "lon":
        hemisferio = "W" if decimal < 0 else "E"
    else:
        raise ValueError('tipo deve ser "lat" ou "lon".')

    valor = abs(decimal)
    graus = int(valor)
    resto_minutos = (valor - graus) * 60
    minutos = int(resto_minutos)
    segundos = round((resto_minutos - minutos) * 60, 2)

    # Evita 60.00" por arredondamento: sobe um minuto.
    if segundos >= 60:
        segundos -= 60
        minutos += 1
    if minutos >= 60:
        minutos -= 60
        graus += 1

    return graus, minutos, segundos, hemisferio


def formatar_gms(graus, minutos, segundos, hemisferio):
    """Formata GMS como texto: 23° 32' 51.00\" S"""
    return f"{graus}° {minutos:02d}' {segundos:05.2f}\" {hemisferio}"


if __name__ == "__main__":
    print("=== Conversor de coordenadas GMS <-> decimal ===")
    print("Exemplo: centro de São Paulo/SP\n")

    lat_gms = (23, 32, 51, "S")
    lon_gms = (46, 38, 10, "W")

    lat_dec = gms_para_decimal(*lat_gms)
    lon_dec = gms_para_decimal(*lon_gms)
    print(f"Latitude : {formatar_gms(*lat_gms)}  ->  {lat_dec}")
    print(f"Longitude: {formatar_gms(*lon_gms)}  ->  {lon_dec}")
    print(f"Google Maps: {lat_dec}, {lon_dec}\n")

    print("Voltando para GMS:")
    print("Latitude :", formatar_gms(*decimal_para_gms(lat_dec, "lat")))
    print("Longitude:", formatar_gms(*decimal_para_gms(lon_dec, "lon")))
