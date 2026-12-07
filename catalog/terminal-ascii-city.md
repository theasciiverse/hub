**A REAL CITY. EVERY BRICK OF IT ASCII.**

Step out onto a street in Midtown Manhattan, or in Tokyo, London, Paris or
anywhere you give the coordinates of, and walk. The buildings are the real
ones from OpenStreetMap, footprint for footprint and storey for storey,
courtyards and all; the streets have their kerbs, lane markings and zebra
crossings, the lamps and traffic lights stand where the streets meet, and
the cars keep to their lanes and wait at red.

The sun is where it really is for that city at this hour. Towers throw
long shadows across the avenues, the haze thickens toward the horizon,
sunset turns the glass gold, and after dark the street lamps pool their
light on the pavement and the windows come on one by one. Press `,` and `.`
to move the sun an hour at a time.

Take off and fly over the roofs, open the map and click anywhere to drop
in there, or turn on the names of the streets and buildings around you.
Every picture is ray traced as you move and sharpens when you stop, then
matched glyph by glyph into ASCII art; press `n` for block characters or
braille instead.

The map is downloaded from OpenStreetMap the first time you visit a city
and kept after that. `procedural` builds an endless invented city that
needs no network at all.

## Controls

- **W A S D** or the **arrows**: walk; hold **Shift** to run
- **J L**: turn; **I K** or **Home End**: look up and down
- **drag** with the mouse: look round; the **wheel** pushes you forward
- **Space**: stop
- **f**: fly or walk; **E C** or **Page Up Page Down**: rise and sink
- **n**: ASCII, octants, sextants, quadrants, half blocks or braille
- **m**: the map; **[ ]** zoom, **click** to go there
- **t**: street and building names; **o**: minimap; **x**: traffic
- **,** and **.**: the sun an hour back or forward; **0**: the sun now
- **h**: help; **q** or **Esc**: quit

## Options

- a city: `manhattan`, `tokyo`, `london`, `paris`, `demo`, `procedural`,
  `"lat,lon"` or `"south,west,north,east"`
- `-r NAME`: start in another renderer; `best` picks blocks for your
  terminal
- `--time HOURS`: start with the sun moved
- `--refresh`: download the map again

## Credits

- ASCII City 2: [Christopher Davis](https://github.com/tweakyourpc/ascii-city-2)
- Asciiverse edition: the web page ported to the terminal, one program for
  Linux, macOS and Windows
- Map data: [OpenStreetMap](https://www.openstreetmap.org/copyright)
  contributors, ODbL
- License: MIT
