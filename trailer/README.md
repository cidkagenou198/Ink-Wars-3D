# The trailer

Rendered with [Bloodshot](https://github.com/anomalyco/bloodshot), a film studio written in Blood.

- `bake.py` works out every frame in Blender (places, lights, lenses) and writes one shot pack.
- `ink_wars.blood` is the film: it reads a shot pack and renders it. Put it in `src/examples/flagship/` of Bloodshot.
- `clean.py` takes the grain out and brings the ink colours back up.
- `title.py` makes title looks as 3D letters.

The Blender scene and the liquid simulations are too big for this repository, so the folder shows how it is made but does not run by itself.
