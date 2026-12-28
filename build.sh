#!/bin/sh
# Compiles the Blood engine and puts it inside the page.
set -e
blood build ink.root -o ink.wasm --emit cdylib --target wasm32-unknown-unknown
python3 -c "
import base64
h=open('web/index.src.html').read()
open('web/index.html','w').write(h.replace('@@WASM@@',base64.b64encode(open('ink.wasm','rb').read()).decode()))"
ls -l ink.wasm web/index.html
