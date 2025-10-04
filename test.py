import unittest

# función a probar
def sumar(a, b):
    return a + b

# clase de prueba
class TestCalculadora(unittest.TestCase):
    def test_sumar_dos_enteros(self):
        self.assertEqual(sumar(2, 3), 5)

    def test_sumar_con_cero(self):
        self.assertEqual(sumar(0, 7), 7)

# esto es lo que dispara las pruebas cuando corres python test.py
if __name__ == "__main__":
    unittest.main()
