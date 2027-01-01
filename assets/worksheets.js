(() => {
  'use strict';
  const config = document.getElementById('ws-config');
  if (!config) return;
  const c = JSON.parse(config.textContent);
  const rows = document.getElementById('ws-rows');
  const status = document.getElementById('ws-status');
  let count = 0;
  function addRow() {
    const row = document.createElement('fieldset');
    row.className = 'ws-row';
    const legend = document.createElement('legend');
    legend.textContent = c.record + ' ' + (++count);
    row.append(legend);
    for (const name of c.labels) {
      const label = document.createElement('label');
      const span = document.createElement('span');
      span.textContent = name;
      const field = document.createElement('input');
      field.type = 'text';
      field.maxLength = 300;
      field.autocomplete = 'off';
      label.append(span,field);
      row.append(label);
    }
    const remove = document.createElement('button');
    remove.type = 'button';
    remove.textContent = c.remove;
    remove.addEventListener('click', () => {
      row.remove();
      if (!rows.childElementCount) addRow();
    });
    row.append(remove); rows.append(row);
  }
  const quoted = value => {
    // Prevent spreadsheet formula injection from user input; numeric/date entries remain readable.
    let text = String(value).replace(/\r?\n/g,' ');
    if (/^[\s]*[=+\-@\t\r]/.test(text) && !/^-\d+(?:[.,]\d+)?$/.test(text)) text = "'" + text;
    return '"' + text.replace(/"/g,'""') + '"';
  };
  function getRows() {
    return [...rows.querySelectorAll('fieldset')].map(row => [...row.querySelectorAll('input')].map(input => input.value.trim())).filter(row => row.some(Boolean));
  }
  document.getElementById('ws-add').addEventListener('click', addRow);
  document.getElementById('ws-clear').addEventListener('click', () => {
    if (getRows().length && !confirm(c.clear)) return;
    rows.replaceChildren(); count=0; status.textContent=''; addRow();
  });
  document.getElementById('ws-print').addEventListener('click', () => window.print());
  document.getElementById('ws-download').addEventListener('click', () => {
    const records=getRows();
    if (!records.length) {status.textContent=c.empty; return;}
    status.textContent='';
    const csv=[c.labels,...records].map(row=>row.map(quoted).join(',')).join('\r\n');
    const url=URL.createObjectURL(new Blob(['\uFEFF',csv],{type:'text/csv;charset=utf-8'}));
    const a=document.createElement('a');
    a.href=url; a.download=c.slug+'.csv'; a.click();
    setTimeout(()=>URL.revokeObjectURL(url),1000);
  });
  addRow();
})();
