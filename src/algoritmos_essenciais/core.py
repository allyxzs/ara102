"""core.py — núcleo do ARA 102 Algoritmos Essenciais.

Busca, ordenação e recursão explicados e praticados: cada algoritmo
devolve o rastro completo de passos (o que comparou, o que trocou),
para a UI mostrar o passo a passo e os testes conferirem o resultado.
Só biblioteca padrão, tudo local e determinístico.
"""

LISTA_DEMO = [42, 7, 19, 73, 3, 58, 25, 11]
MAX_ITENS = 12


class ErroAlgoritmo(ValueError):
    pass


def _validar_lista(lista):
    if not isinstance(lista, list) or not lista:
        raise ErroAlgoritmo("informe uma lista de números, ex.: [42, 7, 19, 73]")
    if len(lista) > MAX_ITENS:
        raise ErroAlgoritmo(
            f"lista com {len(lista)} itens: o limite aqui é {MAX_ITENS}, "
            "para o passo a passo caber na tela")
    valores = []
    for item in lista:
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            raise ErroAlgoritmo(f"a lista só aceita números, achei {item!r}")
        valores.append(int(item))
    return valores


class _Rastro:
    """Acumula passos, comparações e trocas de uma ordenação."""

    def __init__(self, lista):
        self.lista = list(lista)
        self.passos = []
        self.comparacoes = 0
        self.trocas = 0

    def passo(self, descricao, comparando=None, trocou=False):
        self.passos.append({
            "lista": list(self.lista),
            "comparando": comparando or [],
            "trocou": trocou,
            "descricao": descricao,
        })

    def comparar(self, i, j, descricao):
        self.comparacoes += 1
        self.passo(descricao, comparando=[i, j])

    def trocar(self, i, j, descricao):
        self.lista[i], self.lista[j] = self.lista[j], self.lista[i]
        self.trocas += 1
        self.passo(descricao, comparando=[i, j], trocou=True)


def _bubble(r):
    n = len(r.lista)
    for i in range(n - 1):
        trocou_alguma = False
        for j in range(n - 1 - i):
            r.comparar(j, j + 1,
                       f"Comparo vizinhos {r.lista[j]} e {r.lista[j + 1]}: "
                       f"{'o maior vai para a direita' if r.lista[j] > r.lista[j + 1] else 'já estão em ordem'}")
            if r.lista[j] > r.lista[j + 1]:
                r.trocar(j, j + 1, f"Troco {r.lista[j + 1]} ↔ {r.lista[j]} (bolha subindo)")
                trocou_alguma = True
        if not trocou_alguma:
            r.passo("Uma passada inteira sem trocas: já está ordenado, posso parar.")
            break


def _selection(r):
    n = len(r.lista)
    for i in range(n - 1):
        menor = i
        for j in range(i + 1, n):
            r.comparar(menor, j,
                       f"Procurando o menor: {r.lista[j]} é menor que {r.lista[menor]}? "
                       f"{'Sim, novo campeão' if r.lista[j] < r.lista[menor] else 'Não'}")
            if r.lista[j] < r.lista[menor]:
                menor = j
        if menor != i:
            r.trocar(i, menor,
                     f"O menor é {r.lista[menor]}: vai para a posição {i + 1}, que já fica pronta")
        else:
            r.passo(f"A posição {i + 1} já tinha o menor ({r.lista[i]}): nada a trocar.")


def _insertion(r):
    n = len(r.lista)
    for i in range(1, n):
        chave = r.lista[i]
        j = i - 1
        r.passo(f"Pego a carta {chave} e procuro onde ela entra na parte ordenada",
                comparando=[i])
        while j >= 0:
            r.comparar(j, j + 1,
                       f"{r.lista[j]} é maior que {chave}? "
                       f"{'Sim, empurro para a direita' if r.lista[j] > chave else 'Não, achei o lugar'}")
            if r.lista[j] > chave:
                r.lista[j + 1] = r.lista[j]
                r.trocas += 1
                r.passo(f"Empurro {r.lista[j]} uma casa para a direita",
                        comparando=[j, j + 1], trocou=True)
                j -= 1
            else:
                break
        r.lista[j + 1] = chave
        r.passo(f"Encaixo {chave} na posição {j + 2}", comparando=[j + 1], trocou=True)


def _merge(r):
    def mesclar(lo, meio, hi):
        esquerda = r.lista[lo:meio]
        direita = r.lista[meio:hi]
        i = j = 0
        k = lo
        while i < len(esquerda) and j < len(direita):
            r.comparar(lo + i, meio + j,
                       f"Mesclando: {esquerda[i]} (esquerda) × {direita[j]} (direita), "
                       f"o menor entra primeiro")
            if esquerda[i] <= direita[j]:
                r.lista[k] = esquerda[i]
                i += 1
            else:
                r.lista[k] = direita[j]
                j += 1
            r.trocas += 1
            r.passo(f"Coloco {r.lista[k]} na posição {k + 1}", comparando=[k], trocou=True)
            k += 1
        for resto in esquerda[i:] + direita[j:]:
            r.lista[k] = resto
            r.trocas += 1
            r.passo(f"Sobrou {resto}: entra na posição {k + 1}", comparando=[k], trocou=True)
            k += 1

    def dividir(lo, hi):
        if hi - lo <= 1:
            return
        meio = (lo + hi) // 2
        r.passo(f"Divido {r.lista[lo:hi]} em {r.lista[lo:meio]} e {r.lista[meio:hi]} "
                "(dividir para conquistar)")
        dividir(lo, meio)
        dividir(meio, hi)
        mesclar(lo, meio, hi)

    dividir(0, len(r.lista))


def _quick(r):
    def particionar(lo, hi):
        pivo = r.lista[hi]
        r.passo(f"Pivô = {pivo} (último da faixa {lo + 1}–{hi + 1}): "
                "menores à esquerda, maiores à direita", comparando=[hi])
        i = lo - 1
        for j in range(lo, hi):
            r.comparar(j, hi,
                       f"{r.lista[j]} é menor que o pivô {pivo}? "
                       f"{'Sim, vai para o lado esquerdo' if r.lista[j] < pivo else 'Não, fica à direita'}")
            if r.lista[j] < pivo:
                i += 1
                if i != j:
                    r.trocar(i, j, f"Troco {r.lista[j]} ↔ {r.lista[i]} para juntar os menores")
        if i + 1 != hi:
            r.trocar(i + 1, hi, f"Pivô {pivo} entra no lugar definitivo: posição {i + 2}")
        else:
            r.passo(f"Pivô {pivo} já estava no lugar definitivo: posição {hi + 1}",
                    comparando=[hi])
        return i + 1

    def ordenar(lo, hi):
        if lo < hi:
            p = particionar(lo, hi)
            ordenar(lo, p - 1)
            ordenar(p + 1, hi)

    ordenar(0, len(r.lista) - 1)


ORDENACOES = {
    "bubble": {
        "nome": "Bubble Sort (bolha)", "funcao": _bubble,
        "tempo": "O(n²)", "espaco": "O(1)",
        "explicacao": "Compara vizinhos e troca quando estão fora de ordem; "
                      "a cada passada o maior 'borbulha' para o fim.",
    },
    "selection": {
        "nome": "Selection Sort (seleção)", "funcao": _selection,
        "tempo": "O(n²)", "espaco": "O(1)",
        "explicacao": "A cada rodada procura o menor restante e o coloca "
                      "na próxima posição pronta. Poucas trocas, muitas comparações.",
    },
    "insertion": {
        "nome": "Insertion Sort (inserção)", "funcao": _insertion,
        "tempo": "O(n²)", "espaco": "O(1)",
        "explicacao": "Como arrumar cartas na mão: pega uma por vez e encaixa "
                      "no lugar certo da parte já ordenada. Ótimo para listas quase prontas.",
    },
    "merge": {
        "nome": "Merge Sort (mesclagem)", "funcao": _merge,
        "tempo": "O(n log n)", "espaco": "O(n)",
        "explicacao": "Divide a lista ao meio até sobrar um item, depois mescla "
                      "as metades já ordenadas. Rápido e previsível, usa memória extra.",
    },
    "quick": {
        "nome": "Quick Sort (rápido)", "funcao": _quick,
        "tempo": "O(n log n) médio", "espaco": "O(log n)",
        "explicacao": "Escolhe um pivô, separa menores e maiores e repete em cada "
                      "lado. Na prática, costuma ser o mais rápido.",
    },
}


def ordenar(algoritmo, lista):
    if algoritmo not in ORDENACOES:
        raise ErroAlgoritmo(
            f"ordenação desconhecida: {algoritmo!r} "
            f"(use {', '.join(ORDENACOES)})")
    valores = _validar_lista(lista)
    info = ORDENACOES[algoritmo]
    r = _Rastro(valores)
    r.passo(f"Lista inicial: {valores}")
    info["funcao"](r)
    r.passo(f"Pronto: {r.lista}")
    return {
        "algoritmo": algoritmo,
        "nome": info["nome"],
        "tipo": "ordenacao",
        "entrada": valores,
        "resultado": list(r.lista),
        "passos": r.passos,
        "comparacoes": r.comparacoes,
        "trocas": r.trocas,
        "complexidade": {"tempo": info["tempo"], "espaco": info["espaco"]},
        "explicacao": info["explicacao"],
    }


def buscar(tipo, lista, alvo):
    valores = _validar_lista(lista)
    if isinstance(alvo, bool) or not isinstance(alvo, (int, float)):
        raise ErroAlgoritmo("informe o alvo da busca (campo alvo, um número)")
    alvo = int(alvo)
    passos = []
    if tipo == "linear":
        posicao = -1
        for i, v in enumerate(valores):
            achou = v == alvo
            passos.append({
                "lista": list(valores), "comparando": [i], "trocou": False,
                "descricao": f"Olho a posição {i + 1}: é {v}. "
                             f"{'Achei!' if achou else 'Não é o alvo, sigo em frente.'}",
            })
            if achou:
                posicao = i
                break
        return {
            "algoritmo": "linear", "nome": "Busca linear", "tipo": "busca",
            "entrada": valores, "alvo": alvo, "posicao": posicao,
            "encontrado": posicao >= 0, "passos": passos,
            "comparacoes": len(passos), "trocas": 0,
            "complexidade": {"tempo": "O(n)", "espaco": "O(1)"},
            "explicacao": "Olha um por um, do início ao fim. Funciona em qualquer "
                          "lista, mas pode olhar todos os itens.",
        }
    if tipo == "binaria":
        ordenada = sorted(valores)
        lo, hi = 0, len(ordenada) - 1
        posicao = -1
        passos.append({
            "lista": list(ordenada), "comparando": [], "trocou": False,
            "descricao": f"A busca binária exige lista ordenada: uso {ordenada}.",
        })
        while lo <= hi:
            meio = (lo + hi) // 2
            v = ordenada[meio]
            if v == alvo:
                descricao = f"Meio da faixa: posição {meio + 1} é {v}. Achei!"
            elif v < alvo:
                descricao = (f"Meio é {v}, menor que {alvo}: descarto a metade "
                             "esquerda inteira.")
            else:
                descricao = (f"Meio é {v}, maior que {alvo}: descarto a metade "
                             "direita inteira.")
            passos.append({"lista": list(ordenada), "comparando": [meio],
                           "trocou": False, "descricao": descricao})
            if v == alvo:
                posicao = meio
                break
            if v < alvo:
                lo = meio + 1
            else:
                hi = meio - 1
        return {
            "algoritmo": "binaria", "nome": "Busca binária", "tipo": "busca",
            "entrada": ordenada, "alvo": alvo, "posicao": posicao,
            "encontrado": posicao >= 0, "passos": passos,
            "comparacoes": len(passos) - 1, "trocas": 0,
            "complexidade": {"tempo": "O(log n)", "espaco": "O(1)"},
            "explicacao": "Com a lista ordenada, cada olhada descarta metade dos "
                          "candidatos: 1 milhão de itens em ~20 olhadas.",
        }
    raise ErroAlgoritmo(f"busca desconhecida: {tipo!r} (use linear ou binaria)")


def fibonacci(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 0 or n > 25:
        raise ErroAlgoritmo("fibonacci pede n inteiro entre 0 e 25 (acima disso a recursão ingênua explode)")
    chamadas = 0

    def fib(k):
        nonlocal chamadas
        chamadas += 1
        if k < 2:
            return k
        return fib(k - 1) + fib(k - 2)

    valor = fib(n)
    return {
        "algoritmo": "fibonacci", "nome": "Fibonacci recursivo", "tipo": "recursao",
        "n": n, "resultado": valor, "chamadas": chamadas,
        "complexidade": {"tempo": "O(2ⁿ)", "espaco": "O(n)"},
        "explicacao": f"fib({n}) = fib({n - 1}) + fib({n - 2}), até chegar em fib(0)=0 e "
                      f"fib(1)=1. A recursão ingênua recalcula o mesmo valor muitas "
                      f"vezes: {chamadas} chamadas para um único resultado.",
    }


def hanoi(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 1 or n > 8:
        raise ErroAlgoritmo("hanoi pede n inteiro entre 1 e 8 discos")
    movimentos = []

    def mover(k, origem, destino, apoio):
        if k == 0:
            return
        mover(k - 1, origem, apoio, destino)
        movimentos.append({"disco": k, "de": origem, "para": destino})
        mover(k - 1, apoio, destino, origem)

    mover(n, "A", "C", "B")
    return {
        "algoritmo": "hanoi", "nome": "Torre de Hanói", "tipo": "recursao",
        "n": n, "movimentos": movimentos, "total_movimentos": len(movimentos),
        "complexidade": {"tempo": "O(2ⁿ)", "espaco": "O(n)"},
        "explicacao": f"Mover {n} discos leva 2^{n} − 1 = {len(movimentos)} movimentos: "
                      "para mover a torre, primeiro mova a torre menor, depois o "
                      "disco grande, depois a torre menor de novo. Recursão pura.",
    }


def executar(pedido):
    """Ponto único da CLI/API: {algoritmo, lista?, alvo?, n?}."""
    if not isinstance(pedido, dict):
        raise ErroAlgoritmo("o pedido precisa ser um objeto JSON")
    algoritmo = str(pedido.get("algoritmo", "")).strip().lower()
    if algoritmo in ORDENACOES:
        return ordenar(algoritmo, pedido.get("lista", LISTA_DEMO))
    if algoritmo in ("linear", "binaria"):
        return buscar(algoritmo, pedido.get("lista", LISTA_DEMO), pedido.get("alvo"))
    if algoritmo == "fibonacci":
        return fibonacci(pedido.get("n", 10))
    if algoritmo == "hanoi":
        return hanoi(pedido.get("n", 4))
    raise ErroAlgoritmo(
        f"algoritmo desconhecido: {algoritmo!r} (use "
        f"{', '.join(list(ORDENACOES) + ['linear', 'binaria', 'fibonacci', 'hanoi'])})")


def demo():
    comparativo = []
    for algoritmo in ORDENACOES:
        r = ordenar(algoritmo, LISTA_DEMO)
        comparativo.append({
            "algoritmo": algoritmo, "nome": r["nome"],
            "comparacoes": r["comparacoes"], "trocas": r["trocas"],
            "passos": len(r["passos"]), "tempo": r["complexidade"]["tempo"],
        })
    return {
        "agente": "ara102",
        "referencia": "2026-12-16",
        "lista": list(LISTA_DEMO),
        "ordenada": sorted(LISTA_DEMO),
        "comparativo": comparativo,
        "busca_binaria": buscar("binaria", LISTA_DEMO, 25),
        "busca_linear": buscar("linear", LISTA_DEMO, 25),
        "fibonacci": fibonacci(10),
        "hanoi": hanoi(4),
    }


def demo_texto():
    d = demo()
    linhas = [
        "ARA 102 · Algoritmos Essenciais — demo (dados fictícios, referência 2026-12-16)",
        "",
        f"Lista: {d['lista']}  →  ordenada: {d['ordenada']}",
        "",
        "Ordenações na mesma lista:",
    ]
    for c in d["comparativo"]:
        linhas.append(
            f"  {c['nome']:<28} {c['comparacoes']:>2} comparações · "
            f"{c['trocas']:>2} trocas/movimentos · {c['passos']:>2} passos · {c['tempo']}")
    bb, bl = d["busca_binaria"], d["busca_linear"]
    linhas += [
        "",
        f"Buscar 25: binária achou na posição {bb['posicao'] + 1} com "
        f"{bb['comparacoes']} olhadas; linear precisou de {bl['comparacoes']}.",
        f"Fibonacci: fib(10) = {d['fibonacci']['resultado']} com "
        f"{d['fibonacci']['chamadas']} chamadas recursivas.",
        f"Torre de Hanói com 4 discos: {d['hanoi']['total_movimentos']} movimentos "
        "(2^4 − 1).",
    ]
    return "\n".join(linhas) + "\n"


def grafico_svg():
    """Comparações por ordenação na lista da demo (determinístico)."""
    d = demo()
    largura, altura = 920, 460
    margem_e, area_w, topo, slot = 270, 920 - 270 - 110, 108, 62
    maximo = max(c["comparacoes"] for c in d["comparativo"])
    partes = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" '
        f'viewBox="0 0 {largura} {altura}" font-family="Segoe UI, Arial, sans-serif">',
        '<defs><linearGradient id="ciano" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#0d9488"/><stop offset="1" stop-color="#22d3ee"/>'
        "</linearGradient></defs>",
        f'<rect width="{largura}" height="{altura}" rx="24" fill="#04202b"/>',
        '<text x="48" y="50" font-size="27" font-weight="700" fill="#ecfeff">'
        "Comparações para ordenar a mesma lista</text>",
        f'<text x="48" y="76" font-size="14" fill="#8fc7d4">ARA 102 · Algoritmos '
        f'Essenciais — lista {d["lista"]}</text>',
    ]
    for i, c in enumerate(d["comparativo"]):
        y = topo + i * slot
        w = max(round(c["comparacoes"] / maximo * area_w), 44)
        nome = c["nome"].split(" (")[0]
        partes.append(
            f'<text x="{margem_e - 18}" y="{y + 27}" font-size="16" font-weight="700" '
            f'fill="#cffafe" text-anchor="end">{nome}</text>')
        partes.append(
            f'<rect x="{margem_e}" y="{y}" width="{area_w}" height="40" rx="20" '
            'fill="#ffffff" fill-opacity="0.08"/>')
        partes.append(
            f'<rect x="{margem_e}" y="{y}" width="{w}" height="40" rx="20" fill="url(#ciano)"/>')
        partes.append(
            f'<text x="{margem_e + area_w + 16}" y="{y + 27}" font-size="19" '
            f'font-weight="700" fill="#22d3ee">{c["comparacoes"]}</text>')
    partes.append(
        f'<text x="48" y="{altura - 24}" font-size="13" fill="#8fc7d4">'
        "Menos comparações = menos trabalho. Merge e Quick vencem ao dividir o problema.</text>")
    partes.append("</svg>")
    return "\n".join(partes) + "\n"
