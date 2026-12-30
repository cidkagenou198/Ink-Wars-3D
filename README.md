# Ink Battle 3D

A four-against-four ink shooter that runs in the browser. Cover more ground than the other team before the clock runs out.

![A match in the stadium](pictures/battle.jpg)

The game logic, the liquid ink, the bodies, the cloth and every sound are written in **Blood**, a pre-alpha programming language, and compiled to WebAssembly. JavaScript draws the picture, shows the menus and connects the players.

## Real liquid ink

![Ink on a wall](pictures/wall.jpg)

- The floor is a live fluid simulation. Ink heaps up, slumps and flows.
- A blob breaks into parcels when it hits something. On a corner it splits over both sides, wraps round edges and throws drops.
- Ink runs down walls, drips to the floor and pushes loose boxes about.

![A blob on the corner of a box](pictures/corner.jpg)

## What is in it

- Two characters, Volt and Ash
- Six guns modelled in Blender, each with its own reload, in three finishes: Original, Undertow and Hot Wax
- Guns with moving parts: a swinging chain, bendy hoses, a speaker that thumps, a pressure needle, piano keys, and ink that sloshes. All of it is worked out in Blood
- A scope on the Synth-Wave
- A stadium with sliding boxes, lifts, rolling balls and four ink cannons
- Bots on three levels, and rooms for up to eight players
- A team editor: one to four a side, add or remove bots, pick their level, gun and character, and name both teams
- Keyboard and mouse, or touch
- Low, Medium and High graphics, picked to suit the device

| | | |
| --- | --- | --- |
| ![Amp-Fire](pictures/amp-fire.jpg) | ![Street Riot](pictures/street-riot.jpg) | ![Bass Cannon](pictures/bass-cannon.jpg) |
| ![Cyber-Pulse](pictures/cyber-pulse.jpg) | ![Dual Sync](pictures/dual-sync.jpg) | ![Synth-Wave](pictures/synth-wave.jpg) |

## Play it

Online: https://ink-wars-3d.vercel.app

`docs/` holds the finished game as a website. Serve that folder with any web server, or switch on GitHub Pages for it.

    python3 -m http.server --directory docs

## Controls

| Key | What it does |
| --- | --- |
| WASD, mouse, left click | move, aim, fire |
| Space | jump |
| 1 to 6 | change gun |
| R | reload |
| Right click or Z | scope, on the Synth-Wave |
| E | get on or off an ink cannon |
| Q | burst, when it is full |

## Where things are

| Folder | What is in it |
| --- | --- |
| `src/game.blood` | rules, bots, shots, cannons, moving boxes |
| `src/fluid.blood` | the flowing ink |
| `src/splash.blood`, `src/spray.blood` | how a blob breaks up, and the drops it throws |
| `src/body.blood`, `src/cloth.blood`, `src/flag.blood` | how characters, clothes and flags move |
| `src/reload.blood` | reloads and recoil |
| `src/motion.blood` | springs, chain, hoses and moving parts of the guns |
| `src/synth.blood` | every sound |
| `web/arsenal.js` | draws the guns and their finishes |
| `web/cannon.js` | draws the Blender ink cannon |
| `gen/models` | turns the Blender models into game files |
| `web/` | the drawing code and the page |
| `gen/` | scripts that put the page together, and small tests |
| `tools/` | multiplayer tests |

## Build it

You need Blood 0.0.25, Clang, wasm-ld and Python 3. On Windows, use WSL.

    blood test                 # bot matches, sounds, cloth, reloads
    python3 gen/weave.py       # puts the page source together
    sh build.sh                # makes web/index.html
    python3 gen/site.py        # makes the website in site/

`vendor/peerjs.min.js` is [PeerJS](https://github.com/peers/peerjs), used under the MIT licence.
