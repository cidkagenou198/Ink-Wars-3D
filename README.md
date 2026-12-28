# Ink battle 3D

A four-against-four ink shooter for the browser. Cover more ground than the other team before the clock runs out.

The game logic is written in the Blood programming language, in `src/` and compiled to WebAssembly.
JavaScript draws the picture, shows the menus and connects players.

## What is in it

- Two characters, Volt and Ash, with moving cloth and ink that stays on them
- Six guns, each with its own reload
- A stadium with a crowd and a live score screen, sliding boxes, lifts, rolling balls and four ink cannons
- Burst mode, bots on three levels, and rooms for up to eight players
- Keyboard and mouse, or touch

## Where things are

| Folder | What it does |
| --- | --- |
| `src/game.blood` | rules, bots, shots, cannons, moving boxes |
| `src/fluid.blood` | the flowing ink |
| `src/reload.blood` | reload moves and recoil (made from `gen/reload.tpl`) |
| `src/body.blood`, `src/cloth.blood` | how the characters move |
| `src/synth.blood` | every sound |
| `web/` | the page: `index.html` is the finished game in one file |
| `gen/` | scripts that put the page together |

## Run it

Open `web/index.html` in a browser. Playing with friends uses PeerJS outside Claude, so it needs the internet.

To build it again you need Blood 0.0.25, Clang, wasm-ld and Python 3 (on Windows, use WSL):

    blood test                 # bot matches, sounds, cloth, reloads
    python3 gen/weave.py       # puts the page source together
    sh build.sh                # makes web/index.html

Edit reloads in `gen/reload.tpl`, then run `node tables.mjs` inside `gen`.

Hands: `node gen/grasp.mjs` fits both hands of each character round each gun and writes `src/holds.blood`.
`node gen/clip.mjs` tells how far a gun goes into its holder's body, `python3 gen/holds.py` draws every hold close up.
