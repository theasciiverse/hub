**GROOVY, BABY. STILL.**

Your terminal is a lamp, and the wax is warming up. Down on the floor the
blobs sit and soak up the heat, glowing deeper and brighter until one
lets go and drifts upward, yellow-hot at the heart and red at the edges.
Two meet in the middle and melt into one long column; it stretches,
pinches at the waist and parts again. At the top they hang a while,
cool off, and slowly sink back down to start over.

Under the glass are metaballs: every blob pulls on every cell of the
screen, so they don't bump into each other, they flow together like the
real thing. Each run starts from a fresh pour, and the show never repeats.

Make the blobs fatter or thinner, add more wax or take some out, speed it
up or let it crawl. From a terminal you can pour it in any colour you
like, give it a hot rim in a second colour, build it out of your own
characters for a 3D-ish look, or switch on one of three party modes and
let the colours go wild.

**Put the kettle on. Watch it flow.**

## Controls

- **i** / **d**: bigger or smaller blobs
- **I** / **D**: a wider or narrower glowing rim
- **m** / **l**: more or less wax (5 to 20 blobs)
- **+** / **-**: faster or slower
- **q**, **Esc** or **Ctrl+C**: lights out

## Options

Asciiverse starts it as `lavat -g -c FF2000 -k FFEE00 -R 2 -G -s 6`.
From a terminal: `-g` with `-c` and `-k` as hex colours (`RRGGBB`) pours a
gradient from one to the other; without `-g`, `-c` and `-k` take red,
yellow, green, cyan, blue, magenta, white or black, and **c** and **k**
step through them while it runs. `-R` sets the rim (1 to 5), `-r` the
blob size and `-b` their number, `-s` the speed (1 to 10), `-G` gravity
and buoyancy, `-C` keeps all the wax on screen, `-F` draws with your own
characters (`lavat -c blue -R2 -F @@:::::: -r10`), and `-p1` to `-p3` (or
**p**) throws the party. `lavat -h` lists them all.

## Credits

- lavat: [Angel Jumbo](https://github.com/AngelJumbo/lavat)
- Drawn with [termbox2](https://github.com/termbox/termbox2) by nsf and
  Adam Saponara
- Asciiverse edition: one program for Linux, macOS and Windows
- License: MIT
