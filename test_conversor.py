"""Testes do conversor de coordenadas."""

from conversor_coordenadas import decimal_para_gms, gms_para_decimal


def test_sao_paulo_latitude():
    assert gms_para_decimal(23, 32, 51, "S") == -23.5475


def test_sao_paulo_longitude():
    assert gms_para_decimal(46, 38, 10, "W") == -46.636111


def test_norte_e_leste_positivos():
    assert gms_para_decimal(10, 30, 0, "N") == 10.5
    assert gms_para_decimal(10, 30, 0, "E") == 10.5


def test_oeste_em_portugues():
    assert gms_para_decimal(46, 38, 10, "O") == -46.636111


def test_decimal_para_gms():
    assert decimal_para_gms(-23.5475, "lat") == (23, 32, 51.0, "S")
    assert decimal_para_gms(-46.636111, "lon") == (46, 38, 10.0, "W")


def test_ida_e_volta():
    original = (23, 32, 51, "S")
    decimal = gms_para_decimal(*original)
    assert decimal_para_gms(decimal, "lat") == (23, 32, 51.0, "S")
