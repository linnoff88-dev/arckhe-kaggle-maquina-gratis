import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import verifica  # noqa: E402


class TestVerifica(unittest.TestCase):
    def test_meminfo_29gb(self):
        texto = "MemTotal:       30408704 kB\nMemFree:        1000 kB\n"
        self.assertEqual(verifica.parse_meminfo(texto), 29.0)

    def test_meminfo_sem_linha(self):
        self.assertIsNone(verifica.parse_meminfo("MemFree: 1 kB\n"))

    def test_nvidia_smi_duas_t4(self):
        saida = "Tesla T4, 15360\nTesla T4, 15360\n"
        self.assertEqual(verifica.parse_nvidia_smi(saida), [("Tesla T4", 15.0), ("Tesla T4", 15.0)])

    def test_nvidia_smi_vazio_e_lixo(self):
        self.assertEqual(verifica.parse_nvidia_smi(""), [])
        self.assertEqual(verifica.parse_nvidia_smi("erro qualquer\nTesla T4, x\n"), [])

    def test_classifica_tpu_pelos_numeros(self):
        self.assertIn("TPU", verifica.classifica(330.0, 96, []))

    def test_classifica_tpu_pelo_ambiente(self):
        self.assertIn("TPU", verifica.classifica(30.0, 4, [], tpu_no_ambiente=True))

    def test_classifica_duas_gpus_nao_e_tpu(self):
        r = verifica.classifica(29.0, 4, [("Tesla T4", 15.0)] * 2)
        self.assertIn("2 GPUs", r)
        self.assertNotIn("TPU", r)

    def test_classifica_uma_gpu_e_cpu(self):
        self.assertIn("1 GPU", verifica.classifica(29.0, 4, [("Tesla T4", 15.0)]))
        self.assertIn("CPU", verifica.classifica(30.0, 4, []))

    def test_main_roda_e_imprime_conclusao(self):
        import io
        import contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(verifica.main(), 0)
        self.assertIn("Conclusão:", buf.getvalue())
        self.assertIn("RAM total:", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
