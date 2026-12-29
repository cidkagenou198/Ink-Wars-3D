# sh gen/tune.sh weight sticky grow loss
sed -i "s/^const WEIGHT: f32 = .*/const WEIGHT: f32 = $1/; s/^const STICKY: f32 = .*/const STICKY: f32 = $2/; s/let grow = all4([0-9.]*)/let grow = all4($3)/; s/max(grow, all4(-[0-9.]*))/max(grow, all4(-$4))/" src/fluid.blood
sed -i "s/^const SETS: f32 = .*/const SETS: f32 = $5/; s/^const RUNS: f32 = .*/const RUNS: f32 = $6/" src/fluid.blood
sed -i "s/^const LIVE: f32 = .*/const LIVE: f32 = $7/; s/^const STILL: f32 = .*/const STILL: f32 = $8/" src/fluid.blood
rm -f ink.wasm; blood build ink.root -o ink.wasm --emit cdylib --target wasm32-unknown-unknown >/tmp/bl 2>&1 || { tail -5 /tmp/bl; exit 1; }
echo "=== $*"; node gen/wave.mjs | grep "##\|^ *\(9\|30\|70\|239\) "
