import re
# For kept-out files, classify sk matches as standalone/embedded without printing values
p=re.compile(rb'(.{0,1})sk-[A-Za-z0-9_\-]{20,}')
for f in open('kept_out_tokens.txt').read().splitlines():
    k=[l.rstrip('\n').split('\t')[0] for l in open('rg_which.tsv') if l.rstrip('\n').split('\t')[1]==f]
    d=open(f,'rb').read()
    st=sum(1 for m in p.finditer(d) if not re.match(rb'[A-Za-z0-9_]', m.group(1) or b' '))
    em=sum(1 for m in p.finditer(d) if re.match(rb'[A-Za-z0-9_]', m.group(1) or b' '))
    print(k[0] if k else '?', 'sk_standalone=%d sk_embedded=%d'%(st,em), f, sep='\t')
