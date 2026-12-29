const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm')
const html=fs.readFileSync('explorer.html','utf8'),script=html.split('<script>')[1].split('</script>')[0]
new vm.Script(script)
const data=vm.runInNewContext(script.split("$('query').addEventListener")[0]+';({pages,rows,meta,nodes,edges,groups,questions})')
let {pages,rows,meta,nodes,edges,groups,questions}=data
assert.equal(meta.length,30);assert.equal(questions.length,13)
assert.equal(nodes.length,9);assert.equal(edges.length,10)
assert.equal(rows.length,10);assert.equal(rows.filter(r=>r[6]==='PASS').length,6);assert.equal(rows.filter(r=>r[7]==='PASS').length,7)
assert.equal(Object.keys(pages).length,56)
for(let [j,[id,title]] of meta.entries()){
 assert.equal(id,'M'+String(j+1).padStart(2,'0'))
 if(j<27)assert(Object.values(groups).some(g=>g[2].includes(j+1)))
 if(j<14){
 let doc=pages[id.toLowerCase()]
 assert(doc.includes('Original job posting'))
 assert.equal((doc.match(/<h2/g)||[]).length,9)
 assert(pages.readme.includes('href="#'+id+'"'))
 }}
for(let doc of Object.values(pages))for(let [,link] of doc.matchAll(/href="#([^"]+)"/g)){
 let key=link.toLowerCase().replace(/-evidence$/,'')
 assert(Object.hasOwn(pages,key)||['home','flow','map','catalog'].includes(key)||meta.some(m=>m[0].toLowerCase()===key),link)
}
assert(pages['m11-occf-xlsx'].includes('download="OCCF.xlsx"'))
assert(!html.includes('<script src='))
console.log('PASS: 30 roadmap slots, 27 named modules, 14 case studies, offline links, 9 architecture nodes, 10 checks.')

// Check the offline explorer's evidence and navigation without executing browser code.
const model = vm.runInNewContext(
  script.split("$('query').addEventListener")[0] +
  ';({views,routes,tracks,proof,detail,trace,enterprise,bench,outcomes})'
)
assert.deepEqual(Array.from(model.views), ['Enterprise','Architecture','Ecosystem','Engineering','Outcomes'])
assert.equal(new Set(model.routes).size, 5)
for (const route of model.routes) assert(!Object.hasOwn(groups,route), route)
for (const kind of [0,1,2]) assert(model.tracks.some(t => t[0] === kind))
for (const [index,track] of model.tracks.entries()) {
  assert(track[7].every(n => n >= 1 && n <= 27))
  assert(model.trace(index).includes(track[1]))
  const destination = track[8].toLowerCase()
  assert(Object.hasOwn(pages,destination) || /^(engineering|outcomes)-[0-2]$/.test(destination) || destination === 'm27', destination)
}
for (let n=1;n<=14;n++) {
  assert(model.tracks.some(t => t[7].includes(n)), 'Missing connection for M'+n)
  assert(model.detail(n).includes('href="#eco-'+n+'"'))
}
for (const [index,n] of [13,12,14].entries()) {
  const [,source,file,moduleName] = model.proof[n]
  assert(source.includes('def '))
  assert(model.bench(index,false).includes(file+'.json'))
  assert(model.bench(index,true).includes(moduleName+'.py'))
  assert(model.enterprise(index).includes('Orion'))
  const decision = ['BLOCK','EXCEPTION','BLOCK'][index]
  assert.equal(model.proof[12][0][index].decision,decision)
  assert(model.outcomes(index).includes(decision))
}
assert.equal(model.proof[13][0].rows.filter(r => r.person==='P005' && r.checks.separate_admins==='FAIL').length,2)
assert.equal(model.proof[14][0].ranking.find(r=>r.id==='E11').score,4)
console.log('PASS: five experiences, three relationship types, 14 connected modules and recorded decisions.')
