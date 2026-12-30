#!/bin/sh
# Compiles the Blood engine and puts everything into one page.
set -e
blood build ink.root -o ink.wasm --emit cdylib --target wasm32-unknown-unknown
python3 -c "
import base64
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
t=lambda p:open(p).read()
h=t('web/index.src.html')
for k,v in (('GUNS',t('web/guns.js')),('FOLKJS',t('web/folk.js')),('NOISE',t('web/noise.js')),('CANNJS',t('web/cannon.js')),('CANN',b('gen/cannon.pack')),('ARSJS',t('web/arsenal.js')),('GUNP',b('gen/guns.pack')),('VOLT',b('gen/volt.pack')),('ASH',b('gen/ash.pack')),('WASM',b('ink.wasm'))):
    assert h.count('@@'+k+'@@')==1,k
    h=h.replace('@@'+k+'@@',v)
open('web/index.html','w').write(h)"
ls -l ink.wasm web/index.html
