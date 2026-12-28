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
