import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from algoritmos_essenciais import core
from algoritmos_essenciais.cli import main
from algoritmos_essenciais.server import fazer_handler

LISTAS = [
    [42, 7, 19, 73, 3, 58, 25, 11],
    [5, 4, 3, 2, 1],
    [1, 2, 3, 4],
    [7, 7, 7],
    [9],
    [3, 1, 3, 1, 2],
]


class TestOrdenacoes(unittest.TestCase):
    def test_todas_ordenam_e_rastro_termina_ordenado(self):
        for algoritmo in core.ORDENACOES:
            for lista in LISTAS:
                r = core.ordenar(algoritmo, lista)
                self.assertEqual(r["resultado"], sorted(lista), algoritmo)
                self.assertEqual(r["passos"][-1]["lista"], sorted(lista), algoritmo)
                self.assertEqual(r["passos"][0]["lista"], lista, algoritmo)
                for passo in r["passos"]:
                    # Insertion/merge têm duplicatas temporárias no array
                    # (a chave/mescla vive fora dele); o tamanho nunca muda.
                    self.assertEqual(len(passo["lista"]), len(lista), algoritmo)

    def test_numeros_da_demo(self):
        d = core.demo()
        esperado = {
            "bubble": (27, 15), "selection": (28, 5), "insertion": (20, 15),
            "merge": (17, 24), "quick": (18, 7),
        }
        for c in d["comparativo"]:
            self.assertEqual((c["comparacoes"], c["trocas"]),
                             esperado[c["algoritmo"]], c["algoritmo"])

    def test_validacao(self):
        with self.assertRaises(core.ErroAlgoritmo):
            core.ordenar("magico", [1, 2])
        with self.assertRaises(core.ErroAlgoritmo):
            core.ordenar("bubble", list(range(20)))
        with self.assertRaises(core.ErroAlgoritmo):
            core.ordenar("bubble", [1, "dois"])
        with self.assertRaises(core.ErroAlgoritmo):
            core.executar({"algoritmo": "teleporte"})


class TestBuscasERecursao(unittest.TestCase):
    def test_busca_binaria_e_linear(self):
        bb = core.buscar("binaria", core.LISTA_DEMO, 25)
        self.assertTrue(bb["encontrado"])
        self.assertEqual(bb["posicao"], 4)
        self.assertEqual(bb["comparacoes"], 3)
        bl = core.buscar("linear", core.LISTA_DEMO, 25)
        self.assertEqual(bl["comparacoes"], 7)
        nao = core.buscar("binaria", core.LISTA_DEMO, 100)
        self.assertFalse(nao["encontrado"])
        self.assertEqual(nao["posicao"], -1)

    def test_fibonacci_e_hanoi(self):
        fib = core.fibonacci(10)
        self.assertEqual(fib["resultado"], 55)
        self.assertEqual(fib["chamadas"], 177)
        with self.assertRaises(core.ErroAlgoritmo):
            core.fibonacci(99)
        h = core.hanoi(4)
        self.assertEqual(h["total_movimentos"], 15)
        # Simula os movimentos: nunca disco maior sobre menor.
        torres = {"A": [4, 3, 2, 1], "B": [], "C": []}
        for m in h["movimentos"]:
            self.assertEqual(torres[m["de"]][-1], m["disco"])
            if torres[m["para"]]:
                self.assertGreater(torres[m["para"]][-1], m["disco"])
            torres[m["para"]].append(torres[m["de"]].pop())
        self.assertEqual(torres["C"], [4, 3, 2, 1])

    def test_demo_e_grafico_deterministicos(self):
        self.assertEqual(core.demo(), core.demo())
        g1, g2 = core.grafico_svg(), core.grafico_svg()
        self.assertEqual(g1, g2)
        for trecho in ("<svg", "Merge Sort", "Algoritmos Essenciais"):
            self.assertIn(trecho, g1)
        self.assertIn("fib(10) = 55", core.demo_texto())


class TestCliEServidor(unittest.TestCase):
    def test_cli_demo_executar_grafico(self):
        self.assertEqual(main(["demo"]), 0)
        self.assertEqual(main(["--version"]), 0)
        with tempfile.TemporaryDirectory() as tmp:
            pedido = os.path.join(tmp, "pedido.json")
            with open(pedido, "w", encoding="utf-8") as f:
                json.dump({"algoritmo": "binaria", "lista": [5, 1, 9], "alvo": 9}, f)
            self.assertEqual(main(["executar", pedido]), 0)
            svg = os.path.join(tmp, "grafico.svg")
            self.assertEqual(main(["grafico", svg]), 0)
            with open(svg, encoding="utf-8") as f:
                self.assertEqual(f.read(), core.grafico_svg())
        self.assertEqual(main(["comando-que-nao-existe"]), 1)

    def test_servidor_health_demo_post_e_pagina(self):
        servidor = ThreadingHTTPServer(("127.0.0.1", 0), fazer_handler())
        porta = servidor.server_address[1]
        fio = threading.Thread(target=servidor.serve_forever, daemon=True)
        fio.start()
        try:
            base = f"http://127.0.0.1:{porta}"
            with urllib.request.urlopen(base + "/api/health") as r:
                self.assertEqual(json.load(r),
                                 {"ok": True, "agente": "ara102", "porta": 1020})
            with urllib.request.urlopen(base + "/api/demo") as r:
                self.assertEqual(json.load(r)["ordenada"], sorted(core.LISTA_DEMO))
            with urllib.request.urlopen(base + "/") as r:
                pagina = r.read().decode("utf-8")
            self.assertIn("Algoritmos", pagina)
            self.assertIn("anterior", pagina)
            pedido = urllib.request.Request(
                base + "/api/executar",
                data=json.dumps({"algoritmo": "merge",
                                 "lista": core.LISTA_DEMO}).encode(),
                headers={"content-type": "application/json"}, method="POST")
            with urllib.request.urlopen(pedido) as r:
                resultado = json.load(r)
            self.assertEqual(resultado["resultado"], sorted(core.LISTA_DEMO))
            self.assertEqual(resultado["comparacoes"], 17)
        finally:
            servidor.shutdown()
            servidor.server_close()


if __name__ == "__main__":
    unittest.main()
