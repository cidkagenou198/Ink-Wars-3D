s=open('gen/inkpic.py').read()
i=s.index('    A="[104,262]"'); j=s.index("    b.close()")
s=s[:i]+'''    A="[62,222]"
    g.evaluate("()=>{go(1,%s)}"%A);shot("look(0,-.06)")
    print('box before',g.evaluate("[...ink.view('g').slice(1104+55+5,1104+55+7)]"))
    g.evaluate("()=>{const c=1104+12*5,g=ink.view('g');for(let k=0;k<3;k++){shot(62,5,214,0,0,-1.95,4.1,0);go(14,%s)}}"%A);shot("look(0,-.06)")
    for k in range(4): print('box',[round(x,2) for x in g.evaluate("[ink.view('g')[1104+60],ink.view('g')[1105+60],ink.view('g')[1868],ink.view('g')[1869]]")]);g.evaluate("go(20,%s)"%A)
    F="[90,268]"
    g.evaluate("()=>{go(60,%s)}"%F);shot("look(-.02,.50)");g.evaluate("()=>{go(25,%s)}"%F);shot("look(-.02,.50)")
    g.evaluate("()=>{for(let k=0;k<16;k++){shot(86+(k*5)%%14,22+k%%5*2,250,0,.1,-2.4,1,k%%8<5?5:0);go(6,%s)}}"%F);shot("look(-.02,.50)")
    for n in (60,240): g.evaluate("go(%d,%s)"%(n,F));shot("look(-.02,.50)")
    g.evaluate("go(5,[104,222])");shot("look(Math.PI,.35)")
'''+s[j:]
s=s.replace('/tmp/ink.png','/tmp/push.png'); exec(s)
