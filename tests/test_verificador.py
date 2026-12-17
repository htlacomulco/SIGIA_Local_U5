import unittest

from grafo_local import construir_grafo


class MotorSimulado:

    def __init__(self, respuesta):
        self.respuesta = respuesta

    def generar(self, mensajes, max_tokens=180):
        return {"respuesta": self.respuesta}


BASE = (
    "T-201 | P1 | Revisar correo\n"
    "T-202 | P2 | Verificar acceso\n"
    "T-203 | P3 | Programar instalacion"
)


class TestVerificador(unittest.TestCase):

    def validar(self, texto):

        agente = construir_grafo(
            MotorSimulado(texto)
        )

        resultado = agente.invoke({
            "solicitud": "Priorizar tickets"
        })

        return resultado["valido"]

    def test_01_sin_encabezado(self):
        self.assertTrue(self.validar(BASE))

    def test_02_con_encabezado(self):
        self.assertTrue(self.validar(
            "ID | PRIORIDAD | RECOMENDACION\n" + BASE
        ))

    def test_03_prioridad_alterada(self):
        self.assertFalse(self.validar(
            BASE.replace("P1", "P3")
        ))

    def test_04_ticket_desconocido(self):
        self.assertFalse(self.validar(
            BASE.replace("T-201", "T-999")
        ))

    def test_05_ticket_faltante(self):
        self.assertFalse(self.validar(
            "\n".join(BASE.splitlines()[:2])
        ))

    def test_06_orden_incorrecto(self):
        self.assertFalse(self.validar(
            "\n".join(reversed(BASE.splitlines()))
        ))

    def test_07_ticket_duplicado(self):
        self.assertFalse(self.validar(
            BASE + "\n" + BASE.splitlines()[0]
        ))

    def test_08_texto_no_permitido(self):
        self.assertFalse(self.validar(
            "Encabezado desconocido\n" + BASE
        ))


if __name__ == "__main__":
    unittest.main()
