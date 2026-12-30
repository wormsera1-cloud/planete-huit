import subprocess,sys,time
def q(sp,out):
    for i in range(4):
        r=subprocess.run(['curl','-s','-m','90','https://query.wikidata.org/sparql','-H','Accept: text/tab-separated-values','-A','planete-build/1.0','--data-urlencode','query='+sp,'-o',out,'-w','%{http_code}'],capture_output=True,text=True)
        if r.stdout=='200': return sum(1 for _ in open(out))-1
        print(out,r.stdout); time.sleep(8*(i+1))
if __name__=='__main__': print(sys.argv[2],q(open(sys.argv[1]).read(),sys.argv[2]))
