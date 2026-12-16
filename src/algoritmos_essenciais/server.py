"""server.py — servidor local do ARA 102, só em 127.0.0.1:1020."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import core
from .web import PAGINA

PORTA_PADRAO = 1020


def fazer_handler():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _enviar(self, codigo, corpo, tipo="application/json; charset=utf-8"):
            dados = corpo.encode("utf-8") if isinstance(corpo, str) else corpo
            self.send_response(codigo)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length", str(len(dados)))
            self.end_headers()
            self.wfile.write(dados)

        def do_GET(self):
            if self.path == "/":
                self._enviar(200, PAGINA, "text/html; charset=utf-8")
            elif self.path == "/api/health":
                self._enviar(200, json.dumps(
                    {"ok": True, "agente": "ara102", "porta": PORTA_PADRAO},
                    ensure_ascii=False))
            elif self.path == "/api/demo":
                self._enviar(200, json.dumps(core.demo(), ensure_ascii=False))
            else:
                self._enviar(404, json.dumps(
                    {"ok": False, "erro": "rota não encontrada"}, ensure_ascii=False))

        def do_POST(self):
            if self.path != "/api/executar":
                self._enviar(404, json.dumps(
                    {"ok": False, "erro": "rota não encontrada"}, ensure_ascii=False))
                return
            try:
                tamanho = int(self.headers.get("Content-Length", 0))
                if tamanho > 1024 * 1024:
                    raise core.ErroAlgoritmo("corpo da requisição grande demais")
                corpo = json.loads(self.rfile.read(tamanho) or b"{}")
                resultado = core.executar(corpo)
                self._enviar(200, json.dumps(resultado, ensure_ascii=False))
            except (ValueError, core.ErroAlgoritmo) as e:
                self._enviar(400, json.dumps(
                    {"ok": False, "erro": str(e)}, ensure_ascii=False))

    return Handler


def servir(porta=PORTA_PADRAO):
    servidor = ThreadingHTTPServer(("127.0.0.1", porta), fazer_handler())
    print(f"ARA 102 Algoritmos Essenciais em http://127.0.0.1:{porta} (Ctrl+C para parar)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
