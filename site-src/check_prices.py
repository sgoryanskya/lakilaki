# сверка цен: python3 check_prices.py <data.json с текущего сайта>
import json,re,sys,collections
from prices import P
n=lambda s:re.sub(r'[^\d]','',s)
def nums(t): return collections.Counter(re.sub(r'\s','',x) for x in re.findall(r'\d{1,2}[ \u00a0]\d{3}|(?<![\d,])\d{3}(?!\d)',t))
src=[x['text'] for x in json.load(open(sys.argv[1]))['recs'] if 'Записаться |' in x['text'] and x['text'].count('₽')>4]
for (name,_,gr),t in zip(P,src):
    mine=' '.join(' '.join([i[1],i[3]]+[b for _,b in (i[4] if len(i)>4 else [])]) for g in gr for i in g[1])
    a,b=nums(t),nums(mine); heads=re.findall(r'\| ((?:от )?[\d –₽-]*₽[^|]*)\|',t)
    print(name,'| на сайте позиций:',len(heads),'у меня:',sum(len(g[1]) for g in gr),'| нет у меня:',sorted(set(a)-set(b)),'| лишние:',sorted(set(b)-set(a)))
