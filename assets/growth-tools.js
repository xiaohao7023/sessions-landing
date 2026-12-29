(function(){
"use strict";
const $=id=>document.getElementById(id), shell=document.querySelector(".growth-tool");
if(!shell) return;
const pt=shell.dataset.locale==="pt-BR", loc=shell.dataset.locale;
const text=pt?{invalid:"Confira os valores. Use números válidos, sem valores negativos ou separador de milhares.",date:"Informe uma data e intervalo válidos, entre 1 e 30 datas, sem ultrapassar os créditos restantes.",refund:"O reembolso não pode exceder os pagamentos recebidos.",paid:"Recebido",refunded:"Reembolsado",net:"Líquido recebido",total:"Valor combinado",owed:"A receber",credit:"Recebido a mais",copied:"Copiado.",copyError:"Não foi possível copiar. Selecione o resultado e copie manualmente.",header:"data"}:{invalid:"Check the amounts. Use valid non-negative numbers without thousands separators.",date:"Enter a valid date and interval, 1 to 30 dates, not exceeding remaining credits.",refund:"Refunds cannot exceed received payments.",paid:"Received",refunded:"Refunded",net:"Net received",total:"Agreed total",owed:"Outstanding",credit:"Overpaid",copied:"Copied.",copyError:"Could not copy. Select the result and copy it manually.",header:"date"};
let output="", dateList=[];
const form=$("growth-form"), result=$("growth-result"), error=$("growth-error"), summary=$("growth-summary");
function fail(message){output="";dateList=[];summary.replaceChildren();result.hidden=true;error.textContent=message;error.hidden=false;}
function cents(s){
 s=s.trim();
 if(!/^(?:0|[1-9]\d{0,8})(?:[.,]\d{1,2})?$/.test(s)) throw Error(text.invalid);
 const parts=s.replace(",",".").split(".");
 return Number(parts[0])*100+Number((parts[1]||"").padEnd(2,"0"));
}
function sumLines(s){return s.split(/\n/).filter(v=>v.trim()).reduce((sum,v)=>sum+cents(v),0);}
function integer(v,min,max){const n=Number(v);if(!/^\d+$/.test(v)||!Number.isSafeInteger(n)||n<min||n>max)throw Error(text.date);return n;}
function days(first, step, count){
 if(!/^\d{4}-\d{2}-\d{2}$/.test(first))throw Error(text.date);
 const d=new Date(first+"T12:00:00Z");
 if(!Number.isFinite(d.getTime())||d.toISOString().slice(0,10)!==first)throw Error(text.date);
 return Array.from({length:count},(_,i)=>{
  const v=new Date(d.getTime());v.setUTCDate(v.getUTCDate()+i*step);
  const iso=v.toISOString().slice(0,10);
  if(!/^\d{4}-\d{2}-\d{2}$/.test(iso))throw Error(text.date);
  return iso;
 });
}
form.addEventListener("submit",e=>{
 e.preventDefault();error.hidden=true;summary.replaceChildren();$("growth-status").textContent="";
 try{
  if(shell.dataset.tool==="payment"){
   const total=cents($("total").value), paid=sumLines($("paid").value), refund=sumLines($("refund").value);
   if(total<=0||!Number.isSafeInteger(paid)||!Number.isSafeInteger(refund))throw Error(text.invalid);
   if(refund>paid)throw Error(text.refund);
   const net=paid-refund, money=n=>new Intl.NumberFormat(loc,{style:"currency",currency:$("currency").value}).format(n/100);
   const vals=[[text.total,total],[text.paid,paid],[text.refunded,refund],[text.net,net],[text.owed,Math.max(total-net,0)],[text.credit,Math.max(net-total,0)]];
   for(const [name,n] of vals){const dt=document.createElement("dt"),dd=document.createElement("dd");dt.textContent=name;dd.textContent=money(n);summary.append(dt,dd);}
   output=vals.map(([k,v])=>k+": "+money(v)).join("\n");
  }else{
   const n=integer($("count").value,1,30), credits=integer($("credits").value,1,999), mode=$("interval").value;
   if(n>credits)throw Error(text.date);
   const step=mode==="custom"?integer($("custom").value,1,365):integer(mode,7,14);
   dateList=days($("first").value,step,n);const fmt=new Intl.DateTimeFormat(loc,{weekday:"short",year:"numeric",month:"short",day:"numeric",timeZone:"UTC"});
   for(const iso of dateList){const li=document.createElement("li");li.textContent=fmt.format(new Date(iso+"T12:00:00Z"));summary.appendChild(li);}
   output=dateList.join("\n");
  }
  result.hidden=false;
 }catch(e){fail(e.message);}
});
form.addEventListener("reset",()=>{output="";dateList=[];error.hidden=true;result.hidden=true;summary.replaceChildren();if($("custom-label")){ $("custom-label").hidden=true; $("custom").disabled=true; }});
form.addEventListener("input",()=>{output="";dateList=[];error.hidden=true;result.hidden=true;summary.replaceChildren();});
if($("interval")){ const syncCustom=()=>{const active=$("interval").value==="custom";$("custom-label").hidden=!active;$("custom").disabled=!active;};syncCustom();$("interval").addEventListener("change",syncCustom);}
$("growth-copy").addEventListener("click",async()=>{if(!output)return;try{await navigator.clipboard.writeText(output);$("growth-status").textContent=text.copied;}catch(e){$("growth-status").textContent=text.copyError;}});
$("growth-print").addEventListener("click",()=>{if(output)window.print();});
if($("growth-csv"))$("growth-csv").addEventListener("click",()=>{if(!dateList.length)return;const a=document.createElement("a");const url=URL.createObjectURL(new Blob([text.header+"\r\n"+dateList.join("\r\n")+"\r\n"],{type:"text/csv;charset=utf-8"}));a.href=url;a.download="planned-session-dates.csv";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);});
})();
