def calcular_variacion_porcentual(valor_actual, valor_anterior):
    """
    Calcula la variación porcentual entre un valor actual y uno anterior.

    Fórmula:
    (valor_actual - valor_anterior) / valor_anterior * 100
    """

    if valor_anterior == 0:
        return None

    return ((valor_actual - valor_anterior) / valor_anterior) * 100