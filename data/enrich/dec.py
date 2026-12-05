import json,sys
def add(entries):
    with open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'decisions.jsonl'),'a') as f:
        for e in entries:
            f.write(json.dumps(dict(zip(['id','siglos','estilos','conf','src','nota'],e)) if isinstance(e,(list,tuple)) else e,ensure_ascii=False)+'\n')
