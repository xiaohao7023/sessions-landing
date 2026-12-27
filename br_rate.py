"""Source template for Brazilian rate calculator; rendered by build.py."""
BR_RATE_PATH="/pt/calculadora-preco-aula-personal/"
BR_RATE_TITLE="Quanto cobrar por aula de personal trainer? Calculadora grátis"
BR_RATE_DESC="Informe sua renda desejada, seus custos e o número de aulas pagas por semana. Calcule o preço mínimo por sessão e o valor do pacote de aulas, sem cadastro."
BR_RATE_BODY=r'''
<style>
.br-shell{max-width:960px;margin:auto;padding:36px 20px 60px;color:#292522}.br-brand{display:flex;justify-content:space-between;align-items:center;gap:14px;padding-bottom:26px;font-size:14px}.br-shell h1{font-size:clamp(30px,5vw,46px);line-height:1.1;margin:0 0 15px;max-width:23ch}.br-shell h2{font-size:23px;margin:0 0 14px}.br-shell p{line-height:1.6}.br-lead{max-width:65ch;color:#60554e}.br-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;margin:30px 0;align-items:start}.br-panel{padding:24px;border:1px solid #e8ded2;border-radius:18px;background:white;min-width:0}.br-fields{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:15px}.br-field label{font-size:13px;font-weight:650;display:block;margin-bottom:6px}.br-field input{font:inherit;width:100%;box-sizing:border-box;min-height:46px;padding:10px;border-radius:8px;border:1px solid #c5bcb5;color:#292522;background:white}.br-field input:focus{outline:2px solid #e8551f;outline-offset:2px}.br-actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}.br-actions button{min-height:44px;font:inherit;font-weight:650;border-radius:10px;padding:11px 15px;cursor:pointer;border:1px solid #d6c8bd;background:#fff;color:#292522}.br-actions .br-primary{background:#c43e14;border-color:#c43e14;color:#fff;flex:1}.br-actions button:disabled{opacity:.55;cursor:default}.br-result{background:#2b2320;color:#f7f1e8}.br-result h2{color:#f7f1e8}.br-result p{color:#d6c8bb}.br-big{font-size:clamp(28px,4vw,41px);font-weight:800;line-height:1.18;color:#ffd9a8;overflow-wrap:anywhere}.br-stat{display:flex;flex-wrap:wrap;justify-content:space-between;gap:5px 15px;padding:14px 0;border-top:1px solid #62564c}.br-stat span{font-size:14px;color:#d6c8bb}.br-stat strong{margin-left:auto;overflow-wrap:anywhere;max-width:100%;font-variant-numeric:tabular-nums}.br-error{min-height:1.4em;color:#a52618;font-size:14px;margin:8px 0 0}.br-result [hidden]{display:none}.br-cta{background:#fff6ed;border-radius:16px;padding:25px;margin:28px 0}.br-cta .btn{background:#c43e14;color:#fff}.br-cta a{display:inline-flex;margin:6px 8px 4px 0;align-items:center;min-height:44px}.br-faq{margin-top:38px}.br-faq details{border-bottom:1px solid #ddd;padding:14px 0}.br-faq summary{font-weight:650;cursor:pointer;min-height:30px}.br-foot{font-size:13px;color:#60554e;padding:16px 0}.br-shell button:focus-visible,.br-shell a:focus-visible{outline:2px solid #e8551f;outline-offset:3px}
@media(max-width:680px){.br-grid{grid-template-columns:1fr}.br-panel{padding:18px}.br-shell{padding:22px 16px 36px}.br-fields{gap:13px}}
@media(max-width:480px){.br-panel:not(.br-result) .br-actions button{width:100%;flex:auto}}
@media(max-width:360px){.br-fields{grid-template-columns:1fr}.br-brand{flex-wrap:wrap}}
</style>
<main class="br-shell">
<nav class="br-brand" aria-label="Navegação"><a href="/pt/">Agenda do Personal: Coach</a><a href="/tools/trainer-rate-calculator/">English</a></nav>
<h1>Calcule seu preço mínimo por aula de personal trainer</h1>
<p class="br-lead">Descubra quanto cobrar para cobrir seus custos e atingir a renda que você deseja. Use seus próprios números, sem cadastro. Esta é uma estimativa financeira, não uma pesquisa de preços de mercado.</p>
<div class="br-grid">
<section class="br-panel"><h2>Seus números</h2>
<form id="br-form" novalidate><div class="br-fields">
<div class="br-field"><label for="need">Renda líquida desejada por mês (R$)</label><input id="need" inputmode="decimal" value="3000" required></div>
<div class="br-field"><label for="hrs">Horas disponíveis por semana</label><input id="hrs" inputmode="decimal" value="25" required></div>
<div class="br-field"><label for="util">Horas realmente pagas (%)</label><input id="util" inputmode="decimal" value="80" required></div>
<div class="br-field"><label for="dcost">Custo variável por aula (R$)</label><input id="dcost" inputmode="decimal" value="0" required></div>
<div class="br-field"><label for="fcost">Custos fixos mensais (R$)</label><input id="fcost" inputmode="decimal" value="500" required></div>
<div class="br-field"><label for="tax">Impostos e taxas sobre a receita (%)</label><input id="tax" inputmode="decimal" value="0" required></div>
<div class="br-field"><label for="pack">Aulas no pacote</label><input id="pack" inputmode="numeric" value="10" required></div>
<div class="br-field"><label for="now">Preço atual por aula (R$), opcional</label><input id="now" inputmode="decimal" placeholder="Ex.: 50,00"></div>
</div>
<p class="br-error" id="br-error" role="alert"></p>
<div class="br-actions"><button type="submit" class="br-primary">Calcular preço</button><button type="reset">Restaurar exemplos</button></div>
</form><p><small>Uma aula corresponde a uma hora. Informe a taxa que incide sobre a receita; confirme seus impostos com um profissional.</small></p></section>
<section class="br-panel br-result" aria-live="polite" id="br-result"><h2>Seu preço estimado</h2><p id="br-placeholder">Preencha seus dados e clique em Calcular preço.</p>
<div id="br-output" hidden><p>Preço para atingir sua meta</p><div class="br-big" id="br-price"></div>
<div class="br-stat"><span>Preço de equilíbrio por aula</span><strong id="br-be"></strong></div>
<div class="br-stat"><span>Valor estimado do pacote</span><strong id="br-pack"></strong></div>
<div class="br-stat"><span>Aulas pagas por mês (estimativa)</span><strong id="br-paid"></strong></div>
<div id="br-current" hidden><div class="br-stat"><span>Renda líquida mensal ao preço atual</span><strong id="br-net"></strong></div><div class="br-stat"><span>Diferença para a meta</span><strong id="br-gap"></strong></div></div>
<p>Valores arredondados apenas para exibição. O pacote não inclui desconto automático.</p>
<div class="br-actions"><button type="button" id="br-copy">Copiar valores</button><button type="button" id="br-png">Baixar cartão PNG</button></div><p id="br-status" role="status"></p></div></section>
</div>
<section class="br-cta"><h2>Já sabe seu preço?</h2><p>Controle as aulas restantes de cada aluno e acompanhe quando o pacote precisa de renovação.</p><a class="btn" href="/pt/planilha-controle-de-aulas-personal-trainer/">Baixar planilha grátis</a> <a href="https://apps.apple.com/br/app/agenda-do-personal-coach/id6766453138">Conhecer o app para iPhone</a></section>
<section class="br-faq"><h2>Perguntas frequentes</h2>
<details><summary>Como calcular quanto cobrar por aula?</summary><p>Divida a renda desejada e os custos fixos pelas aulas pagas, some o custo variável por aula e ajuste pela taxa sobre a receita.</p></details>
<details><summary>Qual a diferença entre preço de equilíbrio e preço para atingir minha meta de renda?</summary><p>O primeiro cobre os custos; o segundo também busca a renda líquida mensal que você informou.</p></details>
<details><summary>Por que considerar horas realmente pagas?</summary><p>Nem toda hora disponível é vendida. O cálculo usa a proporção paga, com 52 semanas divididas pelos 12 meses.</p></details>
<details><summary>Como calcular o preço de um pacote de aulas?</summary><p>Multiplique o preço por aula pelo número de aulas do pacote. O cálculo não aplica desconto.</p></details>
<details><summary>A calculadora informa impostos ou preços de mercado?</summary><p>Não. Use os custos, as taxas e os objetivos da sua própria atividade. Verifique suas obrigações fiscais com um profissional.</p></details>
</section>
<footer class="br-foot"><a href="/pt/">Início</a> · <a href="mailto:haoapps@dotmail.com">Contato</a> · <a href="https://xiaohao7023.github.io/trainerschedule-legal/privacy.html">Privacidade</a> · <a href="https://xiaohao7023.github.io/trainerschedule-legal/terms.html">Termos</a></footer>
</main>
<script id="br-calculator">
(function(){
"use strict";
function parseBR(input, optional=false){
 const s=String(input).trim();
 if(!s){if(optional)return null;throw Error("Preencha todos os campos obrigatórios.");}
 if(!/^(?:\d+|\d{1,3}(?:\.\d{3})+)(?:,\d{1,2})?$/.test(s))throw Error("Use valores positivos, com vírgula para decimais.");
 const n=Number(s.replace(/\./g,"").replace(",","."));
 if(!Number.isFinite(n)||n>1e8)throw Error("Valor fora do intervalo permitido.");
 return n;
}
function estimate(v){
 const {need,hrs,util,dcost,fcost,tax,pack,now}=v;
 if(hrs<=0||hrs>168||util<=0||util>100||tax>=100||pack<1||pack>10000||!Number.isInteger(pack))throw Error("Confira as horas, percentuais e a quantidade inteira de aulas.");
 const paid=hrs*52*(util/100)/12,t=tax/100;
 const be=(fcost/paid+dcost)/(1-t),price=((need+fcost)/paid+dcost)/(1-t);
 const net=now===null?null:now*paid*(1-t)-fcost-dcost*paid;
 const r={paid,be,price,packQuote:price*pack,net,gap:net===null?null:net-need};
 if(Object.values(r).some(x=>x!==null&&(!Number.isFinite(x)||Math.abs(x)>1e12)))throw Error("Resultado fora do intervalo, confira seus números.");
 return r;
}
if(typeof module!=="undefined"&&module.exports){module.exports={parseBR,estimate};return;}
const $=id=>document.getElementById(id), form=$("br-form"), money=n=>new Intl.NumberFormat("pt-BR",{style:"currency",currency:"BRL"}).format(n), count=n=>new Intl.NumberFormat("pt-BR",{maximumFractionDigits:1}).format(n);
let current=null;
function clearResult(){current=null;$("br-output").hidden=true;$("br-placeholder").hidden=false;$("br-current").hidden=true;$("br-status").textContent="";}
function stringifyResult(){const r=current;return ["Preço estimado por aula: "+money(r.price),"Preço de equilíbrio: "+money(r.be),"Pacote: "+money(r.packQuote),"Aulas pagas/mês: "+count(r.paid),r.net===null?"":"Renda ao preço atual: "+money(r.net),r.gap===null?"":"Diferença para a meta: "+money(r.gap),"Estimativa: sessions.haoapps.tech"].filter(Boolean).join("\n");}
form.addEventListener("submit",e=>{e.preventDefault();clearResult();$("br-error").textContent="";
 try{const v={};for(const id of ["need","hrs","util","dcost","fcost","tax","pack","now"])v[id]=parseBR($(id).value,id==="now");current=estimate(v);}
 catch(err){$("br-error").textContent=err.message;return;}
 const r=current;$("br-placeholder").hidden=true;$("br-output").hidden=false;
 $("br-price").textContent=money(r.price);$("br-be").textContent=money(r.be);$("br-pack").textContent=money(r.packQuote);$("br-paid").textContent=count(r.paid);
 if(r.net!==null){$("br-current").hidden=false;$("br-net").textContent=money(r.net);$("br-gap").textContent=money(r.gap);}
 // Count completion only after real successful submission. Collector not independently verified:
 // no outbound production event until validated and approved. This event stays local.
 document.dispatchEvent(new CustomEvent("br_rate_calculation_success"));
});
form.addEventListener("input",()=>{clearResult();$("br-error").textContent="";});
form.addEventListener("reset",()=>{clearResult();$("br-error").textContent="";});
$("br-copy").addEventListener("click",async()=>{if(!current)return;try{await navigator.clipboard.writeText(stringifyResult());$("br-status").textContent="Valores copiados.";}catch{ $("br-status").textContent="Não foi possível copiar. Selecione os valores na tela.";}});
$("br-png").addEventListener("click",()=>{if(!current)return;const canvas=document.createElement("canvas");canvas.width=900;canvas.height=700;const c=canvas.getContext("2d");
 c.fillStyle="#2b2320";c.fillRect(0,0,900,700);c.fillStyle="#ffd9a8";c.font="bold 34px sans-serif";c.fillText("Seu preço por aula",45,70);c.fillStyle="#ffffff";c.font="28px sans-serif";let y=145;for(const line of stringifyResult().split("\n")){c.fillText(line,45,y,810);y+=66;}canvas.toBlob(blob=>{if(!blob)return;const u=URL.createObjectURL(blob),a=document.createElement("a");a.href=u;a.download="preco-aula-personal.png";a.click();setTimeout(()=>URL.revokeObjectURL(u),30000);},"image/png");});
})();
</script>
'''
def render_br_rate(head, base, beacon):
    # Existing general beacon on other pages remains unchanged; new page waits for verified aggregate collector.
    return head(BR_RATE_TITLE,BR_RATE_DESC,BR_RATE_PATH).replace('<html lang="en">','<html lang="pt-BR">').replace(beacon,'')+'<body>'+BR_RATE_BODY+'</body></html>'
