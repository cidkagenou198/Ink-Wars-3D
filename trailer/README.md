# The trailer

Rendered with [Bloodshot](https://github.com/anomalyco/bloodshot), a film studio written in Blood.

- `bake.py` works out every frame in Blender (places, lights, lenses) and writes one shot pack.
- `ink_wars.blood` is the film: it reads a shot pack and renders it. Put it in `src/examples/flagship/` of Bloodshot.
- `clean.py` takes the grain out and brings the ink colours back up.
- `title.py` makes title looks as 3D letters.

## INK WARS title

![Three-quarter view](title-assets/InkWars-Angle.png)

- Open [InkWars-Title.blend](title-assets/InkWars-Title.blend) in Blender 5.3 to edit the model. Use the master empty to move the assembly. The seven letter pivots are independent of the shared plumbing.
- Import [InkWars-Title.glb](title-assets/InkWars-Title.glb) for the portable mesh and embedded artwork.
- Composite [InkWars-Title.png](title-assets/InkWars-Title.png) over footage as a 4096 × 1120 transparent image.

The swirls and cracks are part of the texture. The hanging drops are geometry. This static title is separate from the Bloodshot film pipeline. The full film scene, liquid caches and rendered movie are not included.
