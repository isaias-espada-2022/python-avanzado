import unittest

def es_numero_primo(numero):
    """Determina si un número es primo.

    Un número primo es un número mayor que 1 que solo tiene dos divisores positivos distintos: 1 y él mismo.

    Args:
        numero (int): El número a evaluar.

    Returns:
        bool: True si el número es primo, False en caso contrario.
    """
    if numero <= 1:
        return False
    for i in range(2, int(numero**0.5) + 1):
        if numero % i == 0:
            return False
    return True

class Test(unittest.TestCase):

    def test_numero_menor_igual_1(self):
        numero = 1
        resultado = es_numero_primo(numero)
        self.assertFalse(resultado)

    def test_numero_primo_false(self):
        numero = 4
        resultado = es_numero_primo(numero)
        self.assertEqual(resultado, False)

    def test_numero_primo_true(self):
        numero = "2"
        resultado = es_numero_primo(numero)
        self.assertTrue(resultado)

if __name__ == "__main__":
    unittest.main()  # Ejecuta las pruebas unitarias si el archivo se ejecuta directamente
