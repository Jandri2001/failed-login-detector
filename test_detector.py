import unittest

from detector import buscar_ataques


def fallo(hora):
    """Crea una línea de fallo a esa hora, siempre desde la misma dirección."""
    return hora + " FAIL ana 203.0.113.5"


class PruebasDetector(unittest.TestCase):

    def test_avisa_con_3_fallos_en_un_minuto(self):
        lineas = [fallo("2026-12-17 20:00:00"), fallo("2026-12-17 20:00:30"),
                  fallo("2026-12-17 20:01:00")]
        self.assertEqual(buscar_ataques(lineas), ["203.0.113.5"])

    def test_no_avisa_con_2_fallos(self):
        lineas = [fallo("2026-12-17 20:00:00"), fallo("2026-12-17 20:00:01")]
        self.assertEqual(buscar_ataques(lineas), [])

    def test_no_avisa_si_los_fallos_estan_separados(self):
        lineas = [fallo("2026-12-17 20:00:00"), fallo("2026-12-17 20:00:30"),
                  fallo("2026-12-17 20:01:01")]
        self.assertEqual(buscar_ataques(lineas), [])

    def test_funciona_al_cruzar_la_medianoche(self):
        lineas = [fallo("2026-12-17 23:59:40"), fallo("2026-12-17 23:59:55"),
                  fallo("2026-12-18 00:00:10")]
        self.assertEqual(buscar_ataques(lineas), ["203.0.113.5"])

    def test_no_mezcla_direcciones(self):
        lineas = ["2026-12-17 20:00:0" + str(n) + " FAIL ana 203.0.113." + str(n)
                  for n in range(3)]
        self.assertEqual(buscar_ataques(lineas), [])

    def test_un_usuario_llamado_FAIL_no_cuenta_como_fallo(self):
        lineas = ["2026-12-17 20:00:00 OK FAIL 203.0.113.5"] * 3
        self.assertEqual(buscar_ataques(lineas), [])

    def test_una_linea_rota_no_para_el_programa(self):
        lineas = ["", "esto no es un acceso"] + [fallo("2026-12-17 20:00:00")] * 3
        self.assertEqual(buscar_ataques(lineas), ["203.0.113.5"])


if __name__ == "__main__":
    unittest.main()
