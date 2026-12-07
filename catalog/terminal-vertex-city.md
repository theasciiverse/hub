**A REAL CITY, DRAWN AS LIGHT.**

Fly over Manhattan, Tokyo, London, Paris or anywhere you give the
coordinates of. The streets and buildings are the real ones from
OpenStreetMap, and where the map ends the city does not: a generated city
carries on to the horizon, its streets turned to match the real ones and
its towers as tall as the real skyline, so wherever you fly there is city
ahead of you.

Four ways to see it, a press of `v` apart:

- **Cityscape**: the city in sunlight and shadow at this very hour, in the
  finest block characters your terminal shows, with sunsets, haze and
  windows lit after dark
- **Wireframe**: every edge glowing on a dark void, hidden lines hidden, in
  five colour schemes from Tron to synthwave; the generated city glows in
  another colour, so you can see where the survey ends
- **ASCII**: the lit city matched glyph by glyph into ASCII art
- **Pixel**: chunky pixels with a film grade

Traffic keeps its lanes and waits at red under lights hung on mast arms.
Walk the streets, take off over the roofs, open the map and click
anywhere to drop in there, and move the sun an hour at a time to watch the
light change.

The map is downloaded from OpenStreetMap the first time you visit a city
and kept after that. `procedural` builds an endless invented city that
needs no network at all.

## Controls

- **v**: next view; **n**: other block characters; **p**: wireframe colours
- **W A S D** or the **arrows**: move; hold **Shift** to go faster
- **J L**: turn; **I K** or **Home End**: look up and down
- **drag** with the mouse: look round; the **wheel** pushes you forward
- **f**: fly or walk; **E C** or **Page Up Page Down**: rise and sink
- **m**: the map; **[ ]** zoom, **click** to go there
- **t**: names; **o**: minimap; **x**: traffic; **Space**: stop
- **,** and **.**: the sun an hour back or forward; **0**: the sun now
- **h**: help; **q** or **Esc**: quit

## Options

- a city: `manhattan`, `tokyo`, `london`, `paris`, `demo`, `procedural`,
  `"lat,lon"` or `"south,west,north,east"`
- `-v NAME`: start in `cityscape`, `wireframe`, `ascii` or `pixel`
- `-p NAME`: wireframe colours, `tron`, `matrix`, `blueprint`, `amber` or
  `synth`
- `--time HOURS`: start with the sun moved
- `--refresh`: download the map again

## Credits

- Vertex City: [Christopher Davis](https://github.com/tweakyourpc/vertex-city)
- Asciiverse edition: the web page ported to the terminal, one program for
  Linux, macOS and Windows
- Map data: [OpenStreetMap](https://www.openstreetmap.org/copyright)
  contributors, ODbL
- License: MIT
