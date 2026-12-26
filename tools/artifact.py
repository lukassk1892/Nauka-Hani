import sys,re,hashlib
s=open(sys.argv[1],encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
def cut(a,b):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+s[j:]
r("  const chips=h('div',{class:'pchips'});\n","")
i=s.index("  function upd(){chips.replaceChildren("); j=s.index("\n",i)
s=s[:i]+"  function upd(){"+s[j:]
r("submit();}},chips,SEL&&","submit();}},SEL&&")
cut("function wChecks(d){","function wReview(){")
cut("function rwChecks(d){","function rwReview(){")
r("parts=wFull(d),checks=wChecks(d),okN=checks.filter(c=>c[0]).length;","parts=wFull(d),n=wordsOf(parts.join(' '));")
r("parts=rwFull(d),checks=rwChecks(d),okN=checks.filter(c=>c[0]).length,n=","parts=rwFull(d),n=")
r("  d.self=d.self||{};\n","")
cut("  const selfBox=h(","  const wa='https://wa.me/?text='+encodeURIComponent('✍️ Moja rozprawka")
r("' słów, lista kontrolna '+okN+'/'+checks.length+'):","' słów):")
s=s.replace("okN===checks.length?'Wszystko na miejscu!':`Lista kontrolna: ${okN} z ${checks.length}`","n>=200?'Gotowe!':`Masz ${n} słów – do 200 brakuje ${200-n}`")
s=s.replace("if(okN===checks.length)confetti();","if(n>=200)confetti();")
for a in ("function wReview(){","function rwReview(){"):
    k=s.index(a); i=s.index("    h('div',{class:'checks'},checks.map",k); j=s.index("    paper,\n",i); s=s[:i]+s[j:]
i=s.index("const RW_SELF=");s=s[:i]+s[s.index("\n",i)+1:]
r(" Na końcu lista kontrolna jak u nauczyciela.","")
r(" Na końcu lista kontrolna sprawdzi, czy niczego nie brakuje.","")
r("gotowe zwroty, lista kontrolna i przykładowa","gotowe zwroty i przykładowa")
r("z gotowymi zwrotami, automatyczną listą kontrolną i wzorem","z gotowymi zwrotami i wzorem")
open(sys.argv[2],'w',encoding='utf-8').write(s)
print(len(s.encode()),hashlib.sha256(s.encode()).hexdigest())
