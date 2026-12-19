import jpype as j, pathlib as pl, json
work=pl.Path('work').resolve()
j.startJVM('-Xmx512m','--add-opens=java.base/java.nio=ALL-UNNAMED','--add-opens=java.base/java.lang=ALL-UNNAMED',classpath=[str(next(work.glob('neo4j-community*'))/'lib/*')],convertStrings=True)
C=j.JClass
m=C("org.neo4j.dbms.api.DatabaseManagementServiceBuilder")(C("java.nio.file.Paths").get(str(work/'indexdb'))).build()
try:
 db=m.database('neo4j');g=json.load(open('work/graph.json'))
 def run(q):
  tx=db.beginTx()
  try:
   r=tx.execute(q);s=r.resultAsString();tx.commit();return s
  finally:tx.close()
 def literal(x):assert x.isalnum();return "'"+x+"'"
 print(run('CREATE CONSTRAINT ids IF NOT EXISTS FOR (n:Entry) REQUIRE n.id IS UNIQUE'))
 print(run('UNWIND ['+','.join('{k:'+literal(d['id'])+',t:'+literal(d['kind'])+'}' for d in g['nodes'])+'] AS a MERGE (n:Entry {id:a.k}) SET n.kind=a.t'))
 print(run('UNWIND ['+','.join('{s:'+literal(d['source'])+',t:'+literal(d['target'])+',w:'+str(int(d['weight']))+'}' for d in g['links'])+'] AS a MATCH (n:Entry {id:a.s}),(t:Entry {id:a.t}) MERGE (n)-[e:INDEXES]->(t) SET e.n=a.w'))
 print(run("MATCH (p:Entry {kind:'paragraph'})-[e:INDEXES]->(k:Entry {id:'call'}) RETURN p.id,e.n ORDER BY p.id"))
 print(run("MATCH (a:Entry {id:'U6'})-[:INDEXES]->(k)<-[:INDEXES]-(b:Entry) WHERE b.id STARTS WITH 'R' RETURN b.id,count(k) AS shared,collect(k.id) ORDER BY shared DESC LIMIT 6"))
 print(run("MATCH (a:Entry)-[e:INDEXES]->(t) RETURN count(DISTINCT a) AS witnesses, count(e) AS relations,count(DISTINCT t) AS terms"))
finally:m.shutdown();j.shutdownJVM()
