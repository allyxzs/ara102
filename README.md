<p align="center">
  <img src="assets/demo.gif" width="820" alt="ARA 102 Algoritmos Essenciais: as barras do Bubble Sort se ordenam passo a passo até a escadinha perfeita">
</p>

<p align="center">
  <img src="assets/logo.svg" width="96" alt="Barras crescentes em gradiente teal-ciano sobre cartão escuro">
</p>

<h1 align="center">ARA 102 — Algoritmos Essenciais</h1>

<p align="center"><em>Busca, ordenação e recursão explicados e praticados, passo a passo, na sua máquina.</em></p>

<p align="center">
  <img src="assets/print.png" width="820" alt="Dashboard escuro teal com vidro e acento ciano: chips de algoritmo no topo e as barras ordenadas como herói, com botões anterior e próximo">
</p>

O **Algoritmos Essenciais** mostra por dentro os algoritmos que todo
programador precisa conhecer: **5 ordenações** (bubble, selection,
insertion, merge e quick), **busca linear e binária** e **recursão**
(Fibonacci e Torre de Hanói). Cada execução devolve o **rastro
completo de passos** — o que foi comparado, o que foi trocado e por
quê, em português — para você avançar e voltar com os botões
**Anterior/Próximo** vendo as barras se mexerem.

É o agente **102**, da família ARA **1xx de Fundamentos &
Aprendizado**: Python só com a biblioteca padrão, sem nuvem, sem
conta, sem telemetria. O servidor escuta só em `127.0.0.1:1020`.

## A demonstração

`./bin/ara102 demo` roda os cinco algoritmos sobre a mesma lista
fictícia `[42, 7, 19, 73, 3, 58, 25, 11]` e imprime sempre os
mesmos números:

| Algoritmo | Comparações | Trocas/movimentos | Tempo |
|---|---:|---:|---|
| Bubble Sort | **27** | 15 | O(n²) |
| Selection Sort | **28** | 5 | O(n²) |
| Insertion Sort | **20** | 15 | O(n²) |
| Merge Sort | **17** | 24 | O(n log n) |
| Quick Sort | **18** | 7 | O(n log n) médio |

E ainda: buscar o **25** leva **3 olhadas** na binária contra **7**
na linear; `fib(10) = 55` custa **177 chamadas** recursivas na
versão ingênua; a Torre de Hanói com 4 discos se resolve em
**15 movimentos** (2⁴ − 1).

<p align="center">
  <img src="assets/grafico.svg" width="820" alt="Gráfico gerado pelo próprio ARA 102: comparações de cada ordenação na lista da demo">
</p>

## Como funciona

Um pedido é um JSON simples — veja
[`exemplo/algoritmo.json`](exemplo/algoritmo.json):

```json
{ "algoritmo": "quick", "lista": [42, 7, 19, 73, 3, 58, 25, 11] }
```

- **Ordenações** (`bubble`, `selection`, `insertion`, `merge`,
  `quick`): lista de até 12 números; resposta com resultado,
  passos narrados, comparações, trocas e complexidade.
- **Buscas** (`linear`, `binaria`): campo `alvo`; a binária ordena
  a lista antes e mostra cada metade descartada.
- **Recursão** (`fibonacci` com `n` até 25, `hanoi` com `n` até 8):
  resultado, custo real em chamadas/movimentos e a explicação do
  porquê de explodir.
- Erros vêm explicados em português (algoritmo desconhecido, lista
  grande demais para o passo a passo, alvo faltando…).

## Como rodar

Pré-requisito: Python 3.10+.

```sh
./bin/ara102 demo                              # comparativo determinístico
./bin/ara102 executar exemplo/algoritmo.json   # passo a passo narrado
./bin/ara102 grafico assets/grafico.svg        # regenera o gráfico
./bin/ara102 serve                             # UI em http://127.0.0.1:1020
make check                                     # testes + gráfico byte a byte
```

## API local (127.0.0.1:1020)

| Rota | O que devolve |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara102","porta":1020}` |
| `GET /api/demo` | comparativo das ordenações, buscas e recursão |
| `POST /api/executar` | `{"algoritmo":"merge","lista":[...]}` → resultado + rastro de passos |

## Testes

`python3 -m unittest discover -s tests` confere que as 5
ordenações ordenam listas variadas (invertida, repetidos, um item),
os números exatos da demo, buscas achando e não achando, Fibonacci
e a validade de cada movimento de Hanói (simulando as torres),
demo e gráfico determinísticos, CLI e servidor (health, demo,
página e POST).

## Privacidade

Tudo roda local: nenhum dado sai da máquina, não há conta nem
telemetria, e o servidor só aceita conexões de `127.0.0.1`.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
