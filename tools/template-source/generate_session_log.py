#!/usr/bin/env python3
"""Generate original HaoApps client session log workbooks (English US & pt-BR).
Requires Python xlsxwriter; actual page generation remains independent.
No external URLs except the product link in the instructions; no network calls.
"""
from pathlib import Path
from datetime import date, datetime
import sys
import xlsxwriter

TODAY = date(2026, 12, 26)  # deterministic sample examples; date checks use TODAY() on open
PACK_COUNT, LOG_COUNT = 100, 500
FIRST = 5  # row 6 in Excel
PACK_LAST = FIRST + PACK_COUNT
LOG_LAST = FIRST + LOG_COUNT
APP_URLS = {"en": "https://apps.apple.com/us/app/client-session-tracker-coach/id6766453138", "pt": "https://apps.apple.com/br/app/agenda-do-personal-coach/id6766453138"}
CONTENT = {
 "en": {
  "suffix":"en-us","currency":'"$"#,##0.00', "date":"mm/dd/yyyy",
  "tabs":["Start here","Packages","Session log"],"title":"PERSONAL TRAINER • SESSION LOG",
  "subtitle":"Free workbook for independent coaches | Client Session Tracker",
  "heading":"Start in three steps",
  "steps":[("01  Record a package","Add one row per prepaid package. Use a unique package ID (letters, numbers, hyphens; not case-sensitive), a client nickname, purchase date, expiry, credits and amount paid."),
           ("02  Log each session","Select the package ID and the session status in the Session log. Only Completed and Charged no-show use one credit; scheduled, cancelled, free and non-charged no-shows use zero. Choose the status according to your own agreed cancellation policy; a penalty is never automatic."),
           ("03  Review what is left","The Packages sheet calculates credits used, credits left and remaining package value. Review packages at 2 or fewer credits, or within 7 days of expiry.")],
  "limits":"For prepaid packs charging one session credit per billable attendance only. Non-package trials and variable-credit sessions are not covered. 100 packs, 500 entries, one row per participant; for group classes, log each participant separately. Update the scheduled row to its new status instead of creating a duplicate.",
  "privacy":"This file stays wherever you save it. Use nicknames or client IDs instead of sensitive details. Do not put medical records or billing-card data here.",
  "sample_note":"The example workbook contains fictional clients only. Use the blank workbook for your own records; examples are not actual customers.",
  "explanation":"Change any sample status or credit count to see formulas update. Do not edit the dark calculation cells. Do not reuse a package ID even when the same client renews. Review any log dated before purchase or after expiry according to your own agreement; the workbook does not decide contractual billing or send payment/reminder messages.",
  "cta":"Ready to stop editing spreadsheets? Client Session Tracker",
  "cta_detail":"Book on your phone, log completed sessions and see remaining credits for each client. Optional Apple Calendar integration is available in Settings.",
  "p_title":"PACKAGES","p_sub":"One row per purchased package. Blue headers = inputs; green headers = formulas.",
  "p_note":"Unique package ID • Dates are local • Amount is package total (USD) • Renewal indicator is for review only.",
  "p_cols":["Package ID","Client nickname","Purchase date","Expiry date","Credits purchased","Amount paid (USD)","Credits used","Credits left","Remaining value (USD)","Review status"],
  "s_title":"SESSION LOG","s_sub":"One row per person per session. Use a package ID from Packages.",
  "s_note":"No automatic deduction for bookings/cancellations. Choose whether a no-show is charged according to your policy. Only Charged no-show uses a credit.",
  "s_cols":["Session date","Package ID","Status","Notes (optional)","Credits used","Check row"],
  "status":["Completed","Charged no-show","Scheduled","Cancelled","Free","Non-charged no-show"],
  "renew":"RENEW SOON","expired":"EXPIRED","active":"ACTIVE","over":"REVIEW OVERUSE","dup":"REVIEW DUPLICATE","incomplete":"REVIEW REQUIRED","invalid":"CHECK INPUT","ok":"OK","missing":"CHECK PACKAGE ID",
  "pack_example":[("P-001","Alex",date(2026,12,1),date(2027,1,12),10,500),("P-002","Sam",date(2026,12,10),date(2027,1,5),5,300),("P-003","Jamie",date(2026,12,18),date(2027,2,15),8,480)],
  "sample_logs":[(date(2026,12,2),"P-001","Completed",""),(date(2026,12,6),"P-001","Completed",""),(date(2026,12,9),"P-001","Cancelled",""),(date(2026,12,13),"P-001","Completed",""),(date(2026,12,20),"P-001","Charged no-show",""),(date(2026,12,23),"P-001","Completed",""),(date(2026,12,12),"P-002","Completed",""),(date(2026,12,15),"P-002","Completed",""),(date(2026,12,22),"P-002","Completed",""),(date(2026,12,28),"P-002","Scheduled",""),(date(2026,12,21),"P-003","Free",""),(date(2026,12,24),"P-003","Completed",""),(date(2026,12,25),"P-003","Non-charged no-show","")],
 },
 "pt": {
  "suffix":"pt-br","currency":'"R$" #,##0.00', "date":"dd/mm/yyyy",
  "tabs":["Comece aqui","Pacotes","Registro de sessões"],"title":"PERSONAL TRAINER • CONTROLE DE AULAS",
  "subtitle":"Planilha gratuita para profissionais autônomos | Agenda do Personal: Coach",
  "heading":"Comece em três passos",
  "steps":[("01  Cadastre um pacote","Preencha uma linha para cada pacote pré-pago. Use um ID único (letras, números, hífens; sem distinção de maiúsculas), apelido do aluno, data da compra, validade, aulas contratadas e valor pago."),
           ("02  Registre cada aula","Escolha o ID do pacote e o status no Registro de sessões. Somente Realizada e Falta cobrada descontam um crédito; Agendada, Cancelada, Cortesia e Falta sem cobrança não descontam. Escolha o status conforme sua política combinada com o aluno; não há penalidade automática."),
           ("03  Confira o saldo","A aba Pacotes calcula aulas usadas, saldo e valor restante. Revise pacotes com até 2 aulas restantes ou com vencimento em até 7 dias.")],
  "limits":"Para pacotes pré-pagos em que cada aula cobrada desconta um crédito. Não abrange aulas avulsas experimentais nem descontos de créditos variáveis. 100 pacotes, 500 registros, uma linha por aluno inclusive em aulas em grupo. Ao concluir um agendamento, atualize a linha existente em vez de duplicá-la.",
  "privacy":"O arquivo fica onde você o salvar. Use apelidos ou identificadores em vez de dados pessoais sensíveis. Não inclua prontuários nem dados de cartão.",
  "sample_note":"O arquivo de exemplo contém alunos fictícios. Use a planilha em branco para seus próprios registros; os exemplos não são clientes reais.",
  "explanation":"Altere o status de uma aula ou a quantidade contratada de exemplo para ver as fórmulas atualizarem. Não edite as células de cálculo. Na renovação, crie um novo ID de pacote. Revise registros anteriores à compra ou posteriores ao vencimento conforme o acordo com o aluno; a planilha não decide cobranças contratuais nem envia pagamentos ou avisos.",
  "cta":"Quer deixar de atualizar planilhas? Client Session Tracker",
  "cta_detail":"Agende pelo celular, registre aulas realizadas e veja o saldo por aluno. A integração opcional com o Calendário da Apple está disponível nos Ajustes.",
  "p_title":"PACOTES","p_sub":"Uma linha por pacote contratado. Cabeçalhos azuis = entradas; verdes = cálculos.",
  "p_note":"ID de pacote único • Datas no formato brasileiro • Valor total em reais (BRL) • Alerta apenas para revisão.",
  "p_cols":["ID do pacote","Apelido do aluno","Data da compra","Validade","Aulas contratadas","Valor pago (BRL)","Aulas usadas","Saldo de aulas","Valor restante (BRL)","Status do pacote"],
  "s_title":"REGISTRO DE SESSÕES","s_sub":"Uma linha por aluno a cada aula. Use o ID da aba Pacotes.",
  "s_note":"Agendamentos e cancelamentos não descontam aulas. Escolha falta cobrada ou sem cobrança conforme sua política. Somente Falta cobrada desconta uma aula.",
  "s_cols":["Data da aula","ID do pacote","Status","Observações (opcional)","Aulas usadas","Verificar linha"],
  "status":["Realizada","Falta cobrada","Agendada","Cancelada","Cortesia","Falta sem cobrança"],
  "renew":"RENOVAR EM BREVE","expired":"VENCIDO","active":"ATIVO","over":"REVISAR SALDO","dup":"ID DUPLICADO","incomplete":"PREENCHER DADOS","invalid":"REVISAR DADOS","ok":"OK","missing":"REVISAR ID DO PACOTE",
  "pack_example":[("P-001","Ana",date(2026,12,1),date(2027,1,12),10,1000),("P-002","Bruno",date(2026,12,10),date(2027,1,5),5,600),("P-003","Camila",date(2026,12,18),date(2027,2,15),8,960)],
 },
}
# Localize statuses and same fictional workflow; prices are illustrative currency-native inputs.
CONTENT["pt"]["sample_logs"] = [(d,p,CONTENT["pt"]["status"][CONTENT["en"]["status"].index(s)],n) for d,p,s,n in CONTENT["en"]["sample_logs"]]
CONTENT["pt"]["cta"] = "Quer deixar de atualizar planilhas? Agenda do Personal: Coach"

def quote_sheet(s):
    return "'" + s.replace("'", "''") + "'"
def xlstr(s):
    return '"' + s.replace('"','""') + '"'
def dt(d):
    return datetime(d.year,d.month,d.day)
def literal_criteria(cell):
    return f'"="&SUBSTITUTE(SUBSTITUTE(SUBSTITUTE({cell},"~","~~"),"*","~*"),"?","~?")'
def invalid_id(cell):
    return "OR("+",".join(f'ISNUMBER(FIND("{token}",{cell}))' for token in ("*","?","~"," ","<",">","="))+")"

def make(out,l,demo):
    c=CONTENT[l]; name=f'personal-trainer-session-log-{c["suffix"]}'+('-example' if demo else '')+'.xlsx'
    path=out/name
    wb=xlsxwriter.Workbook(str(path))
    wb.set_properties({"title":c["title"],"author":"HaoApps","company":"HaoApps","comments":"Original blank template; sample data is fictional."})
    wb.set_calc_mode('auto')
    intro,packs,logs=(wb.add_worksheet(x) for x in c["tabs"])
    psh,lsh=map(quote_sheet,c["tabs"][1:])
    money=c["currency"]; date_format=c["date"]
    navy="#14324B"; blue="#2B6594"; teal="#207C69"; light="#E9F6F1"; warn="#FFF1D0"; red="#FDE6E3"
    def fmt(**k): return wb.add_format(k)
    hero=fmt(bg_color=navy,font_color="white",font_size=18,bold=True,valign='vcenter')
    sub=fmt(bg_color="#E9F1F6",font_color=navy,font_size=12,bold=True,valign='vcenter',text_wrap=True)
    note=fmt(font_color="#526575",font_size=10,text_wrap=True,valign='vcenter')
    intro_body=fmt(font_color=navy,font_size=12,text_wrap=True,valign='vcenter')
    intro_heading=fmt(font_color=teal,font_size=13,bold=True,valign='vcenter')
    intro_link=fmt(font_color="#156AA8",underline=1,font_size=13,bold=True,valign='vcenter')
    input_h=fmt(bg_color=blue,font_color="white",bold=True,text_wrap=True,valign='vcenter')
    calc_h=fmt(bg_color=teal,font_color="white",bold=True,text_wrap=True,valign='vcenter')
    inp=fmt(bg_color="#FFFFFF",bottom=1,bottom_color="#E4EBF0",font_color=navy)
    inpnum=fmt(bg_color="#FFFFFF",bottom=1,bottom_color="#E4EBF0",font_color=navy,num_format="0")
    inpdate=fmt(bg_color="#FFFFFF",bottom=1,bottom_color="#E4EBF0",font_color=navy,num_format=date_format)
    inpmoney=fmt(bg_color="#FFFFFF",bottom=1,bottom_color="#E4EBF0",font_color=navy,num_format=money)
    calc=fmt(bg_color=light,bottom=1,bottom_color="#D4E9E2",font_color="#174C40")
    calcnum=fmt(bg_color=light,bottom=1,bottom_color="#D4E9E2",font_color="#174C40",num_format="0")
    calcmoney=fmt(bg_color=light,bottom=1,bottom_color="#D4E9E2",font_color="#174C40",num_format=money)
    warnfmt=fmt(bg_color=warn,font_color="#8A5322",bold=True)
    errorfmt=fmt(bg_color=red,font_color="#9B2929",bold=True)
    for ws in (intro,packs,logs):
        ws.hide_gridlines(2)
        ws.set_landscape()
        ws.set_paper(9 if l=='pt' else 1)
        ws.fit_to_pages(1,0)
        ws.set_margins(0.35,0.35,0.45,0.45)
    intro.set_column("A:H",13)
    intro.set_row(0,34);intro.merge_range("A1:H1",c["title"],hero)
    intro.set_row(1,32);intro.merge_range("A2:H2",c["subtitle"],sub)
    intro.merge_range("A4:H4",c["heading"],intro_heading)
    row=4
    for title,body in c["steps"]:
        intro.merge_range(row,0,row,7,title,intro_heading)
        intro.set_row(row+1,52); intro.merge_range(row+1,0,row+1,7,body,intro_body)
        row+=3
    for summary in (c["limits"],c["privacy"],c["sample_note"],c["explanation"]):
        intro.set_row(row,72); intro.merge_range(row,0,row,7,summary,note);row+=1
    intro.set_row(row+1,30)
    intro.merge_range(row+1,0,row+1,7,"",intro_link); intro.write_url(row+1,0,APP_URLS[l],intro_link,c["cta"])
    intro.set_row(row+2,46);intro.merge_range(row+2,0,row+2,7,c["cta_detail"],intro_body)
    intro.print_area(0,0,row+2,7)
    for ws,title,s,notes,cols,calc_start,widths in [
        (packs,c['p_title'],c['p_sub'],c['p_note'],c['p_cols'],6,[15,23,14,14,18,19,15,15,24,24]),
        (logs,c['s_title'],c['s_sub'],c['s_note'],c['s_cols'],4,[15,17,21,39,18,24])
    ]:
        n=len(cols)
        ws.set_row(0,32);ws.merge_range(0,0,0,n-1,title,hero)
        ws.set_row(1,30);ws.merge_range(1,0,1,n-1,s,sub)
        ws.set_row(2,32);ws.merge_range(2,0,2,n-1,notes,note)
        ws.set_row(4,32)
        for i,x in enumerate(cols):
            ws.set_column(i,i,widths[i]); ws.write(4,i,x,input_h if i<calc_start else calc_h)
        ws.freeze_panes(FIRST,2)
        ws.repeat_rows(0,4)
        ws.autofilter(4,0,PACK_LAST-1 if ws is packs else LOG_LAST-1,n-1)
    paid=set(c['status'][:2])
    sample=c['pack_example'] if demo else []
    slogs=c['sample_logs'] if demo else []
    wb.define_name('Package_IDs', f'={psh}!$A$6:$A${PACK_LAST}')
    packs.data_validation(FIRST,0,PACK_LAST-1,0,{"validate":"custom","value":f'=OR(A6="",AND(NOT({invalid_id("A6")}),COUNTIF($A$6:$A$105,{literal_criteria("A6")})=1))',"error_title":"Unique ID","error_message":"Use a unique package ID."})
    # Input controls. Pasted cells can bypass validation, so formula review status is separate.
    packs.data_validation(FIRST,4,PACK_LAST-1,4,{"validate":"integer","criteria":">=","value":1})
    packs.data_validation(FIRST,5,PACK_LAST-1,5,{"validate":"decimal","criteria":">=","value":0})
    logs.data_validation(FIRST,1,LOG_LAST-1,1,{"validate":"list","source":"=Package_IDs","ignore_blank":True})
    logs.data_validation(FIRST,2,LOG_LAST-1,2,{"validate":"list","source":c["status"],"ignore_blank":True})
    for i in range(PACK_COUNT):
        r=FIRST+i; e=r+1
        if i < len(sample):
            pid,client,pdate,expiry,qty,fee=sample[i]
            packs.write(r,0,pid,inp);packs.write(r,1,client,inp)
            packs.write_datetime(r,2,dt(pdate),inpdate);packs.write_datetime(r,3,dt(expiry),inpdate)
            packs.write_number(r,4,qty,inpnum);packs.write_number(r,5,fee,inpmoney)
            used=sum(s in paid for _,p,s,_ in slogs if p==pid)
            left=qty-used; val=round(max(left,0)*fee/qty,2)
            state=c['expired'] if expiry<TODAY else c['renew'] if left<=2 or (expiry-TODAY).days<=7 else c['active']
        else:
            for j,f in enumerate((inp,inp,inpdate,inpdate,inpnum,inpmoney)):packs.write_blank(r,j,None,f)
            used=left=val=state=""
        packs.write_formula(r,6,f'=IF(OR(A{e}="",{invalid_id(f"A{e}")},COUNTIF($A$6:$A${PACK_LAST},{literal_criteria(f"A{e}")})<>1),"",SUMIF({lsh}!$B$6:$B${LOG_LAST},{literal_criteria(f"A{e}")},{lsh}!$E$6:$E${LOG_LAST}))',calcnum,used)
        packs.write_formula(r,7,f'=IF(OR(A{e}="",NOT(ISNUMBER(E{e})),NOT(ISNUMBER(G{e}))),"",E{e}-G{e})',calcnum,left)
        packs.write_formula(r,8,f'=IF(OR(A{e}="",NOT(ISNUMBER(E{e})),E{e}<=0,NOT(ISNUMBER(F{e})),NOT(ISNUMBER(H{e}))),"",ROUND(MAX(0,H{e})*F{e}/E{e},2))',calcmoney,val)
        f=(f'=IF(COUNTA(A{e}:F{e})=0,"",IF(OR(A{e}="",B{e}="",C{e}="",D{e}="",E{e}="",F{e}=""),{xlstr(c["incomplete"])},'
           f'IF({invalid_id(f"A{e}")},{xlstr(c["invalid"])},IF(COUNTIF($A$6:$A${PACK_LAST},{literal_criteria(f"A{e}")})>1,{xlstr(c["dup"])},IF(OR(NOT(ISNUMBER(E{e})),E{e}<1,E{e}<>INT(E{e}),NOT(ISNUMBER(F{e})),F{e}<0,NOT(ISNUMBER(C{e})),NOT(ISNUMBER(D{e})),D{e}<C{e}),{xlstr(c["invalid"])},'
           f'IF(H{e}<0,{xlstr(c["over"])},IF(D{e}<TODAY(),{xlstr(c["expired"])},IF(OR(H{e}<=2,D{e}<=TODAY()+7),{xlstr(c["renew"])},{xlstr(c["active"])}))))))))')
        packs.write_formula(r,9,f'=IFERROR({f[1:]},{xlstr(c["invalid"])})',calc,state)
    for i in range(LOG_COUNT):
        r=FIRST+i; e=r+1
        if i<len(slogs):
            sdate,pid,st,notes=slogs[i]
            logs.write_datetime(r,0,dt(sdate),inpdate);logs.write(r,1,pid,inp); logs.write(r,2,st,inp); logs.write(r,3,notes,inp)
            status=c["ok"];used=int(st in paid)
        else:
            for j,f in enumerate((inpdate,inp,inp,inp)):logs.write_blank(r,j,None,f)
            status=used=""
        rank=f'COUNTIF({psh}!$A$6:$A${PACK_LAST},{literal_criteria(f"B{e}")})'
        # Input order checks precede billing; unknown or duplicate IDs never silently deduct.
        checks=f'=IF(COUNTA(A{e}:D{e})=0,"",IF(OR(A{e}="",B{e}="",C{e}=""),{xlstr(c["incomplete"])},IF(OR(NOT(ISNUMBER(A{e})),{invalid_id(f"B{e}")},AND({",".join(f"C{e}<>{xlstr(s)}" for s in c["status"])})),{xlstr(c["invalid"])},IF({rank}<>1,{xlstr(c["missing"])},{xlstr(c["ok"])}))))'
        logs.write_formula(r,5,checks,calc,status)
        credit=f'=IF(F{e}<>{xlstr(c["ok"])},"",IF(OR(C{e}={xlstr(c["status"][0])},C{e}={xlstr(c["status"][1])}),1,0))'
        logs.write_formula(r,4,credit,calcnum,used)
    packs.conditional_format(FIRST,9,PACK_LAST-1,9,{"type":"text","criteria":"containing","value":c["renew"],"format":warnfmt})
    for bad in ("expired","over","dup","incomplete","invalid"):
        packs.conditional_format(FIRST,9,PACK_LAST-1,9,{"type":"text","criteria":"containing","value":c[bad],"format":errorfmt})
    for bad in ("missing","incomplete","invalid"):
        logs.conditional_format(FIRST,5,LOG_LAST-1,5,{"type":"text","criteria":"containing","value":c[bad],"format":errorfmt})
    packs.print_area(0,0,PACK_LAST-1,9);logs.print_area(0,0,LOG_LAST-1,5)
    wb.close()
    return path
def main():
    out=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'generated'
    out.mkdir(parents=True,exist_ok=True)
    for lang in CONTENT:
        for sample in (False,True):
            print(make(out,lang,sample))
if __name__=='__main__': main()
