# Inicio da atividade de criaçao de 3 funçoes para subtração e multiplicação

def test_subtrair_dois_numeros_positivos():
    # Testa a subtração de dois números positivos
    # ARRANGE
    a = 10
    b = 4

    # ACT
    resultado = subtrair(a, b)

    # ASSERT
    assert resultado == 6


def test_subtrair_com_resultado_negativo():
    # Testa uma subtração com resultado negativo
    # ARRANGE
    a = 3
    b = 8

    # ACT
    resultado = subtrair(a, b)

    # ASSERT
    assert resultado == -5


def test_subtrair_envolvendo_zero():
    # Testa subtração envolvendo zero
    # ARRANGE
    a = 0
    b = 5

    # ACT
    resultado = subtrair(a, b)

    # ASSERT
    assert resultado == -5


def test_multiplicar_dois_numeros_positivos():
    # Testa a multiplicação de dois números positivos
    # ARRANGE
    a = 4
    b = 5

    # ACT
    resultado = multiplicar(a, b)

    # ASSERT
    assert resultado == 20


def test_multiplicar_por_zero():
    # Testa multiplicação por zero
    # ARRANGE
    a = 7
    b = 0

    # ACT
    resultado = multiplicar(a, b)

    # ASSERT
    assert resultado == 0


def test_multiplicar_numeros_negativos():
    # Testa multiplicação de números negativos
    # ARRANGE
    a = -3
    b = -6

    # ACT
    resultado = multiplicar(a, b)

    # ASSERT
    assert resultado == 18