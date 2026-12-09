**GROOVY, BABY. STILL.**

Your terminal is a lamp, and the wax is warming up. Down on the floor the
blobs sit and soak up the heat until one grows light enough to let go and
rise, yellow at the heart and red at the edges. Two meet halfway and melt
into one long column; it stretches, pinches at the waist and parts again.
Up at the top they hang under the cap, cooling, until they are heavy
enough to sink back down and start over.

Under the glass are metaballs: every blob pulls on every cell of the
screen, so they never bump into each other, they flow together like the
real thing, and the colour burns brightest wherever two of them merge.
Each run starts from a fresh pour, and the show never repeats.

Make the blobs fatter or thinner, pour in more wax or take some out, speed
it up or let it crawl. From a terminal you can pour it in any colour you
like, give it a rim in a second colour, build it out of your own
characters for a 3D-ish look, or throw a party: a new colour every single
frame, at the core, the rim or both. Zoom your terminal out and the lamp
grows finer.

**Put the kettle on. Watch it flow.**

## Controls

- **i** / **d**: bigger or smaller blobs
- **I** / **D**: a wider or narrower rim, down to none at all
- **m** / **l**: more or less wax (5 to 20 blobs)
- **+** / **-**: faster or slower
- **q**, **Esc** or **Ctrl+C**: lights out

## Options

Asciiverse starts it as `lavat -g -c FF2000 -k FFEE00 -R 2 -G -s 6`: a
gradient from red to yellow, with gravity and buoyancy. From a terminal,
`-g` with `-c` and `-k` as hex colours (`RRGGBB`) pours a gradient from
one to the other. Without `-g`, `-c` and `-k` take red, yellow, green,
cyan, blue, magenta, white or black, **c** and **k** step through them
while it runs, and `-p1` to `-p3` (or **p**) throws the party. `-R` sets
the rim (1 to 5), `-r` the blob size and `-b` their number, `-s` the speed
(1 to 10), `-G` turns on gravity and buoyancy, `-C` keeps all the wax on
screen, and `-F` draws with your own characters
(`lavat -c blue -R2 -F @@:::::: -r10`). `lavat -h` lists them all.

## Credits

- lavat: [Angel Jumbo](https://github.com/AngelJumbo/lavat)
- Drawn with [termbox2](https://github.com/termbox/termbox2) by nsf and
  Adam Saponara
- Asciiverse edition: Asciiverse
- License: MIT
