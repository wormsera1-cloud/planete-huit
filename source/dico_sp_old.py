# rejoue l'ancien générateur (caches) sans rien écrire, pour récupérer D, Q et leurs attributs
import sys,os,re
sys.dont_write_bytecode=True
def load():
    a=open('/tmp/w/build/fus_sp.py').read();b=open('/tmp/w/build/fus_sp2.py').read();c=open('/tmp/w/build/fus_sp3.py').read()
    b=b.replace("exec(open('/tmp/w/build/fus_sp3.py').read())",c)
    b=b.split("# ---------- contrôle et écriture")[0]
    b=b.replace("z=z,cur=lg","qid=x,z=z,cur=lg")
    a=a.replace("exec(open('/tmp/w/build/fus_sp2.py').read())",b)
    a=a.replace("teams=teams[p],","bid=p,teams=teams[p],").replace("first=y.get('firstName',name)","did=did,first=y.get('firstName',name)")
    g={'__name__':'old'}
    import builtins,io,contextlib
    ro=builtins.open
    def op(f,m='r',*x,**k):
        if ('w' in m or 'a' in m): raise RuntimeError('écriture interdite '+str(f))
        return ro(f,m,*x,**k)
    g['__builtins__']=dict(builtins.__dict__,open=op)
    cwd=os.getcwd()
    with contextlib.redirect_stdout(io.StringIO()): exec(a,g)
    os.chdir(cwd)
    return g
