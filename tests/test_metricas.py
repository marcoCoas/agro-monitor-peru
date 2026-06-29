from src.analysis.metricas import calcular_variacion_porcentual


def test_calcular_variacion_porcentual_positiva():
    resultado = calcular_variacion_porcentual(120, 100)
    assert resultado == 20


def test_calcular_variacion_porcentual_negativa():
    resultado = calcular_variacion_porcentual(80, 100)
    assert resultado == -20


def test_calcular_variacion_porcentual_con_valor_anterior_cero():
    resultado = calcular_variacion_porcentual(100, 0)
    assert resultado is None