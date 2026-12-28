const fs=require('fs'),assert=require('assert'),html=fs.readFileSync('explorer.html','utf8'),map={},location={hash:''},window={scrollTo(){}},nav=[0,1,2,3].map(()=>({setAttribute(){}})),document={querySelectorAll:()=>nav,getElementById(id){assert(html.includes('id='+id)||html.includes('id="'+id+'"'));return map[id]??={value:id==='scope'?'All scopes':'',setAttribute(){}}},createElement(){return {click(){}}}}
eval(html.split('<script>')[1].split('</script>')[0]+`
assert.equal(items.length,30);assert.equal(rows.length,10);
assert.equal(items.filter(x=>x[2]==="Initial"&&x[3].includes("Accepted synthetic MVP")).length,14);assert(items[10][3].includes("Orion control decisions"));assert(html.includes("M01–M14 accepted for the synthetic enterprise"));
for(let j=0;j<4;j++)view(j)
for(let j=0;j<9;j++){diagram(j);assert($('node').innerHTML.includes(nodes[j][2]))}
for(let j=0;j<10;j++){i=j;for(let u=0;u<4;u++){k=u;mode(0);assert($('stats').innerHTML.includes('6 PASS'));mode(1);assert($('stats').innerHTML.includes('7 PASS'))}}
for(let [g,n] of [['Initial',14],['Extended',13],['Reserved',3]]){$('scope').value=g;catalog();assert.equal($('total').textContent,n+' matches')}
assert.equal(items[26][2],"Extended");assert(items[26][3].startsWith("Scoped"));assert(items[26][4].includes("#m27-review-design"));
download('json');download('md');console.log('OK',edges.length,items.length,rows.length)
`)
