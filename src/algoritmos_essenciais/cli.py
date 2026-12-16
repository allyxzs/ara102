"""cli.py — comandos do ARA 102: demo, executar, grafico, serve."""
import json
import sys

from . import __version__, core
from .server import PORTA_PADRAO, servir

USO = """ARA 102 · Algoritmos Essenciais — busca, ordenação e recursão explicados e praticados

Uso:
  ara102 demo
  ara102 executar exemplo/algoritmo.json
  ara102 grafico [caminho.svg]
  ara102 serve [--porta 1020]
  ara102 --version"""


def _executar_arquivo(caminho):
    with open(caminho, encoding="utf-8") as f:
        pedido = json.load(f)
    r = core.executar(pedido)
    print(f"{r['nome']} — tempo {r['complexidade']['tempo']}, "
          f"espaço {r['complexidade']['espaco']}")
    print(r["explicacao"])
    print()
    if r["tipo"] == "ordenacao":
        for i, passo in enumerate(r["passos"], 1):
            print(f"  {i:>2}. {passo['lista']}  {passo['descricao']}")
        print(f"\nResultado: {r['resultado']} "
              f"({r['comparacoes']} comparações, {r['trocas']} trocas/movimentos)")
    elif r["tipo"] == "busca":
        for i, passo in enumerate(r["passos"], 1):
            print(f"  {i:>2}. {passo['descricao']}")
        if r["encontrado"]:
            print(f"\nAlvo {r['alvo']} encontrado na posição {r['posicao'] + 1} "
                  f"com {r['comparacoes']} olhadas.")
        else:
            print(f"\nAlvo {r['alvo']} não está na lista "
                  f"({r['comparacoes']} olhadas).")
    elif r["algoritmo"] == "fibonacci":
        print(f"fib({r['n']}) = {r['resultado']} "
              f"({r['chamadas']} chamadas recursivas)")
    elif r["algoritmo"] == "hanoi":
        for i, m in enumerate(r["movimentos"], 1):
            print(f"  {i:>2}. disco {m['disco']}: {m['de']} → {m['para']}")
        print(f"\nTotal: {r['total_movimentos']} movimentos.")
    return 0


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print(USO, file=sys.stderr)
        return 1
    comando, resto = args[0], args[1:]
    try:
        if comando in ("--version", "-v", "version"):
            print(f"ara102 {__version__}")
            return 0
        if comando == "demo":
            print(core.demo_texto(), end="")
            return 0
        if comando == "executar":
            if not resto:
                raise core.ErroAlgoritmo(
                    "informe o arquivo: ara102 executar exemplo/algoritmo.json")
            return _executar_arquivo(resto[0])
        if comando == "grafico":
            destino = resto[0] if resto else "assets/grafico.svg"
            with open(destino, "w", encoding="utf-8") as f:
                f.write(core.grafico_svg())
            print(f"gráfico escrito em {destino}")
            return 0
        if comando == "serve":
            porta = PORTA_PADRAO
            if "--porta" in resto:
                porta = int(resto[resto.index("--porta") + 1])
            servir(porta)
            return 0
        print(USO, file=sys.stderr)
        return 1
    except (core.ErroAlgoritmo, OSError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
