export PATH=$HOME/.local/blood:$PATH; cd "$(dirname "$0")"; python3 gen/weave.py && sh build.sh | tail -1 && python3 -c "
h=open('web/index.html').read(); i=h.rindex('<script>'); open('/tmp/g.js','w').write(h[i+8:h.rindex('</script>')])" && node --check /tmp/g.js && echo syntax ok
