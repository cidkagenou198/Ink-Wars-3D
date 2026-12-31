cd .; export BLOODSHOT_TRACE=cpu
python3 bake.py board $1 2>&1 | grep "^pack\|Error\|line [0-9]" | cut -c1-120
n=$(echo $1 | tr ',' '\n' | wc -l); rm -rf out/board out/boardc
timeout 500 bloodshot/target/ink_wars --set pack=packs/board.pack --set spp=8 --set bounces=3 --set smooth=0 --size 640x360 --scale 1 --stills out/board --at $(seq -s, 0 $((n-1)) | sed 's/\([0-9]*\)/f\1/g') 2>&1 | tail -1
python3 clean.py out/board out/boardc; python3 - $n <<'P'
import sys;from PIL import Image
n=int(sys.argv[1]);S=Image.new('RGB',(1920,270*-(-n//4)))
for i in range(n):S.paste(Image.open(f'out/boardc/f{i}.png').resize((480,270),3),(i%4*480,i//4*270))
S.save('out/sheet.jpg',quality=90)
P
