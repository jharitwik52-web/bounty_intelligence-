import ast, pathlib, argparse, json

def review(source):
    tree=ast.parse(source)
    results=[]
    for n in ast.walk(tree):
        if isinstance(n,ast.ExceptHandler) and n.type is None:
            results.append({'line':n.lineno,'rule':'bare-except','advice':'Catch specific exceptions'})
        if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in ('eval','exec'):
            results.append({'line':n.lineno,'rule':'dynamic-execution','advice':'Avoid dynamic execution of untrusted input'})
    return results

def benchmark():
    samples=[('eval(x)',1),('exec(x)',1),('print(x)',0),('try:\n pass\nexcept:\n pass',1),('try:\n pass\nexcept ValueError:\n pass',0)]
    for source,expected in samples:
        assert len(review(source))==expected
    print('5/5 synthetic checks passed')

if __name__=='__main__':
    p=argparse.ArgumentParser(description='Review owned local Python source')
    p.add_argument('file',nargs='?'); p.add_argument('--benchmark',action='store_true'); a=p.parse_args()
    if a.benchmark: benchmark()
    elif a.file: print(json.dumps(review(pathlib.Path(a.file).read_text()),indent=2))
    else: p.print_help()
