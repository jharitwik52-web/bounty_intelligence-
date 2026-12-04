const assert=require('node:assert/strict');
const workflow=require('./champion_intelligence.json');
function run(name,rows){const node=workflow.nodes.find(n=>n.name===name);return new Function('$input',node.parameters.jsCode)({all:()=>rows.map(json=>({json}))}).map(x=>x.json);}
const base={person:'Test',company:'Example',evidence:'CTO hiring',source_url:'https://example.com/job',source_date:'2026-01-01',event_type:'leadership_hiring'};
assert.equal(run('Validate and deduplicate',[base,base,{...base,source_date:'bad'},{...base,evidence:''}]).length,1);
const rows=run('Champion intelligence routing',[base,{...base,event_type:'buyer_request'},{...base,event_type:'unknown'}]);
assert.equal(rows[0].priority,'high');assert.equal(rows[0].buying_intent,'inferred_or_unknown');assert.equal(rows[1].buying_intent,'direct_claim_needs_verification');assert.equal(rows[2].queue,'watchlist');assert.ok(rows.every(r=>r.human_review));console.log('Champion logic assertions passed');
