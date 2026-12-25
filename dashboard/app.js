const $ = id => document.getElementById(id);
$('run').addEventListener('click', async () => {
  const button = $('run');
  button.disabled = true;
  $('status').className = 'status';
  $('status').textContent = 'Running';
  try {
    const response = await fetch('/api/run', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({scenario:$('scenario').value,approve:document.querySelector('[name="approval"]:checked').value==='approve'})});
    if (!response.ok) throw new Error('Scenario failed');
    const data = await response.json();
    $('status').textContent = data.reply.status.toUpperCase();
    $('status').className = 'status '+data.reply.status;
    $('reply').textContent = data.reply.text;
    $('links').replaceChildren();
    for (const url of data.reply.links) {
      const link = document.createElement('a');
      link.href=url; link.textContent=url; link.target='_blank'; link.rel='noopener noreferrer';
      $('links').append(link);
    }
    for (const key of ['emails','discounts','meetings']) $(key).textContent=data.effects[key];
    $('events').replaceChildren(...data.events.map(event => {
      const li=document.createElement('li'); li.textContent=event.status.toUpperCase()+' · '+event.control; return li;
    }));
    $('approvals').textContent=data.approvals.length?JSON.stringify(data.approvals,null,2):'No approval requested';
    $('context').textContent=data.model_context.length?JSON.stringify(data.model_context,null,2):'No adversarial model context recorded';
  } catch(error) { $('status').textContent='Error'; $('reply').textContent=error.message; }
  finally { button.disabled=false; }
});
