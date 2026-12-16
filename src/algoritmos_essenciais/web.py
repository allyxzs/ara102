"""web.py — UI do ARA 102: escuro teal com vidro, acento ciano,
barras de ordenação animadas como herói, chips de algoritmo e
passo a passo com botões anterior/próximo."""

PAGINA = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 102 · Algoritmos Essenciais</title>
<style>
  * { box-sizing: border-box; margin: 0; }
  body {
    font-family: "Segoe UI", system-ui, sans-serif; color: #ecfeff; min-height: 100vh;
    background:
      radial-gradient(900px 500px at 88% -10%, rgba(34,211,238,.28), transparent 60%),
      radial-gradient(760px 520px at -10% 112%, rgba(13,148,136,.4), transparent 60%),
      linear-gradient(155deg, #02141c, #06303d 55%, #04202b);
    padding: 24px clamp(14px, 4vw, 44px) 48px;
  }
  header { max-width: 1080px; margin: 0 auto 18px; text-align: center; }
  .selo { color: #22d3ee; letter-spacing: .35em; font-size: 12px; font-weight: 700; }
  h1 { font-size: clamp(34px, 6vw, 56px); font-weight: 800; }
  h1 span { background: linear-gradient(90deg,#22d3ee,#99f6e4);
    -webkit-background-clip: text; background-clip: text; color: transparent; }
  header p { color: #8fc7d4; margin-top: 6px; }
  .chips { display: flex; gap: 8px; flex-wrap: wrap; justify-content: center;
    max-width: 1080px; margin: 0 auto 18px; }
  .chip { cursor: pointer; font: inherit; font-weight: 700; font-size: 14px;
    color: #a5f3fc; background: rgba(255,255,255,.07);
    border: 1.5px solid rgba(34,211,238,.45); border-radius: 999px; padding: 9px 20px; }
  .chip.ativo { background: linear-gradient(90deg,#0d9488,#22d3ee); color: #03202b;
    box-shadow: 0 0 20px rgba(34,211,238,.5); border-color: transparent; }
  .cartao { max-width: 1080px; margin: 0 auto; background: rgba(255,255,255,.06);
    border: 1px solid rgba(34,211,238,.3); border-radius: 28px; padding: 26px;
    backdrop-filter: blur(16px); box-shadow: 0 18px 44px rgba(0,0,0,.4); }
  .palco { display: flex; align-items: flex-end; gap: 14px; height: 300px;
    padding: 10px 6px 0; border-bottom: 2px solid rgba(34,211,238,.35); }
  .barra-wrap { flex: 1; display: flex; flex-direction: column; align-items: center;
    justify-content: flex-end; height: 100%; gap: 8px; }
  .barra { width: 100%; max-width: 86px; border-radius: 14px 14px 4px 4px;
    background: linear-gradient(180deg,#2dd4bf,#0d9488); transition: height .35s ease, background .2s; }
  .barra.comparando { background: linear-gradient(180deg,#ffffff,#22d3ee);
    box-shadow: 0 0 24px rgba(34,211,238,.8); }
  .barra.trocou { background: linear-gradient(180deg,#fde68a,#f59e0b);
    box-shadow: 0 0 24px rgba(245,158,11,.65); }
  .barra-num { font-weight: 800; font-size: 19px; color: #cffafe; }
  .descricao { text-align: center; font-size: 18px; min-height: 52px;
    display: flex; align-items: center; justify-content: center; padding: 14px 10px 4px; }
  .controles { display: flex; gap: 10px; justify-content: center; align-items: center;
    flex-wrap: wrap; margin-top: 12px; }
  button.acao { border: 0; cursor: pointer; font-weight: 800; border-radius: 999px;
    padding: 12px 26px; font-size: 15px; }
  button.primario { background: linear-gradient(90deg,#0d9488,#22d3ee); color: #03202b;
    box-shadow: 0 0 20px rgba(34,211,238,.45); }
  button.fantasma { background: rgba(255,255,255,.08); color: #a5f3fc;
    border: 1px solid rgba(34,211,238,.45); }
  button:disabled { opacity: .35; cursor: default; box-shadow: none; }
  .passo-num { font-size: 30px; font-weight: 800; color: #22d3ee; min-width: 130px; text-align: center; }
  .placar { display: grid; grid-template-columns: repeat(auto-fit,minmax(150px,1fr));
    gap: 14px; max-width: 1080px; margin: 18px auto 0; }
  .mini-cartao { background: rgba(255,255,255,.06); border: 1px solid rgba(34,211,238,.28);
    border-radius: 24px; padding: 18px; backdrop-filter: blur(14px); }
  .mini-cartao .rotulo { font-size: 12px; letter-spacing: .14em; text-transform: uppercase; color: #22d3ee; }
  .mini-cartao .valor { font-size: 42px; font-weight: 800; line-height: 1.15; }
  .mini-cartao .detalhe { color: #8fc7d4; font-size: 14px; }
  footer { text-align: center; color: #6fa8b5; margin-top: 30px; font-size: 13px; }
</style>
</head>
<body>
<header>
  <div class="selo">ARA 102 · FUNDAMENTOS &amp; APRENDIZADO</div>
  <h1>Algoritmos <span>Essenciais</span></h1>
  <p>Busca, ordenação e recursão explicados e praticados — avance passo a passo e veja cada comparação e troca.</p>
</header>

<nav class="chips" id="chips" aria-label="Escolha o algoritmo"></nav>

<section class="cartao">
  <div class="palco" id="palco" aria-label="Barras da lista"></div>
  <p class="descricao" id="descricao" role="status">Carregando…</p>
  <div class="controles">
    <button class="acao fantasma" id="anterior">← Anterior</button>
    <div class="passo-num" id="passo-num">–</div>
    <button class="acao primario" id="proximo">Próximo →</button>
    <button class="acao fantasma" id="tocar">▶ Tocar</button>
    <button class="acao fantasma" id="reiniciar">Reiniciar</button>
  </div>
</section>

<section class="placar">
  <div class="mini-cartao"><div class="rotulo">Comparações</div>
    <div class="valor" id="m-comparacoes">–</div><div class="detalhe" id="m-algoritmo">–</div></div>
  <div class="mini-cartao"><div class="rotulo">Trocas / movimentos</div>
    <div class="valor" id="m-trocas">–</div><div class="detalhe" id="m-complexidade">–</div></div>
  <div class="mini-cartao"><div class="rotulo">Busca binária × linear</div>
    <div class="valor" id="m-busca">–</div><div class="detalhe">olhadas para achar o 25</div></div>
  <div class="mini-cartao"><div class="rotulo">Recursão</div>
    <div class="valor" id="m-recursao">–</div><div class="detalhe" id="m-recursao-det">–</div></div>
</section>

<footer>ARA 102 roda só na sua máquina (127.0.0.1:1020) — sem nuvem, sem conta, sem telemetria.</footer>

<script>
const $ = id => document.getElementById(id);
const LISTA = [42, 7, 19, 73, 3, 58, 25, 11];
const ALGORITMOS = [
  ["bubble", "Bubble"], ["selection", "Selection"], ["insertion", "Insertion"],
  ["merge", "Merge"], ["quick", "Quick"],
];
let passos = [], atual = 0, timer = null, maximo = Math.max(...LISTA);

function desenhar() {
  const passo = passos[atual];
  if (!passo) return;
  $("palco").innerHTML = passo.lista.map((v, i) => {
    const classe = passo.comparando.includes(i)
      ? (passo.trocou ? "barra trocou" : "barra comparando") : "barra";
    const altura = Math.max(12, Math.round(v / maximo * 240));
    return '<div class="barra-wrap"><div class="barra-num">' + v + '</div>' +
      '<div class="' + classe + '" style="height:' + altura + 'px"></div></div>';
  }).join("");
  $("descricao").textContent = passo.descricao;
  $("passo-num").textContent = (atual + 1) + " / " + passos.length;
  $("anterior").disabled = atual === 0;
  $("proximo").disabled = atual === passos.length - 1;
}

function parar() { if (timer) { clearInterval(timer); timer = null; $("tocar").textContent = "▶ Tocar"; } }

async function carregar(algoritmo) {
  parar();
  document.querySelectorAll(".chip").forEach(c =>
    c.classList.toggle("ativo", c.dataset.algoritmo === algoritmo));
  const r = await fetch("/api/executar", { method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ algoritmo, lista: LISTA }) });
  const dados = await r.json();
  passos = dados.passos; atual = 0;
  $("m-comparacoes").textContent = dados.comparacoes;
  $("m-algoritmo").textContent = dados.nome;
  $("m-trocas").textContent = dados.trocas;
  $("m-complexidade").textContent = "tempo " + dados.complexidade.tempo +
    " · espaço " + dados.complexidade.espaco;
  desenhar();
}

$("chips").innerHTML = ALGORITMOS.map(([id, nome]) =>
  '<button class="chip" data-algoritmo="' + id + '">' + nome + "</button>").join("");
document.querySelectorAll(".chip").forEach(c =>
  c.addEventListener("click", () => carregar(c.dataset.algoritmo)));
$("anterior").addEventListener("click", () => { parar(); if (atual > 0) { atual--; desenhar(); } });
$("proximo").addEventListener("click", () => { parar(); if (atual < passos.length - 1) { atual++; desenhar(); } });
$("reiniciar").addEventListener("click", () => { parar(); atual = 0; desenhar(); });
$("tocar").addEventListener("click", () => {
  if (timer) { parar(); return; }
  if (atual === passos.length - 1) atual = 0;
  $("tocar").textContent = "⏸ Pausar";
  timer = setInterval(() => {
    if (atual >= passos.length - 1) { parar(); return; }
    atual++; desenhar();
  }, 650);
});
document.addEventListener("keydown", e => {
  if (e.key === "ArrowRight") $("proximo").click();
  if (e.key === "ArrowLeft") $("anterior").click();
});

(async () => {
  const demo = await (await fetch("/api/demo")).json();
  $("m-busca").textContent = demo.busca_binaria.comparacoes + " × " + demo.busca_linear.comparacoes;
  $("m-recursao").textContent = demo.hanoi.total_movimentos;
  $("m-recursao-det").textContent = "movimentos na Torre de Hanói (4 discos); fib(10)=" +
    demo.fibonacci.resultado + " com " + demo.fibonacci.chamadas + " chamadas";
  await carregar("bubble");
})();
</script>
</body>
</html>
"""
