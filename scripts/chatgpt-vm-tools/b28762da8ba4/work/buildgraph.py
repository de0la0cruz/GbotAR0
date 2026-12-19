import os,sys,json
from pathlib import Path
from collections import Counter
from graphify import build,cluster,export
inv=json.load(open('work/inventory.json')); pars=json.load(open('work/pars.json')); terms=json.load(open('work/patterns.json'))
nodes=[];edges=[];rows=[]
for k in terms:nodes.append(dict(id=k,label=k,file_type='document',source_file='patterns.json',kind='term'))
for d in inv+pars:
 k=d['key'];src='inventory.json' if k.startswith('S') else 'S00'
 nodes.append(dict(id=k,label=k,file_type='document',source_file=src,kind='file' if k[0]=='S' else 'paragraph'))
 for term,v in d['counts'].items():
  edges.append(dict(source=k,target=term,relation='indexes',confidence='EXTRACTED',weight=v,source_file=src))
  rows.append((k,term,int(v)))
g=build.build_from_json(dict(nodes=nodes,edges=edges),directed=False,dedup=False)
cm=cluster.cluster(g)
export.to_json(g,cm,'work/graph.json',force=True)
export.to_cypher(g,'work/import.cypher')
print(len(nodes),len(edges),len(g),g.number_of_edges(),len(cm),flush=True)
from pyspark.sql import SparkSession,functions as f
os.environ['SPARK_LOCAL_IP']='127.0.0.1';os.environ['PYSPARK_PYTHON']=sys.executable
sp=SparkSession.builder.master('local[2]').appName('Hap').config('spark.ui.enabled','false').config('spark.sql.shuffle.partitions','3').config('spark.sql.warehouse.dir',str(Path('work/spark').resolve())).getOrCreate()
frame=sp.createDataFrame(rows,['id','term','n'])
out=frame.groupBy('term',f.substring('id',1,1).alias('scope')).agg(f.sum('n').alias('n'),f.countDistinct('id').alias('support')).orderBy('term','scope').collect()
Path('work/spark.json').write_text(json.dumps([r.asDict() for r in out],indent=1))
sp.stop()
