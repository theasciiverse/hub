**A REAL CITY, DRAWN AS LIGHT.**

Fly over Manhattan, Tokyo, London, Paris or any spot on Earth you give the
coordinates of. The streets and buildings are the real ones from
OpenStreetMap, and where the map runs out the city keeps going: a
generated city carries on toward the horizon, its streets turned to line
up with the real ones and its towers grown to the height of the real
skyline. Land on a roof, switch to the wireframe, and you can see exactly
where the map's knowledge ends: the surveyed city glows in one colour,
the imagined one in another.

Four ways to see it, a press of `v` apart:

- **Cityscape**: the city in sunlight and shadow at this very hour, in the
  finest block characters your terminal shows, with sunsets, haze and
  windows lit after dark
- **Wireframe**: every edge glowing on a dark void, hidden lines hidden, in
  five colour schemes from Tron to synthwave
- **ASCII**: the lit city matched glyph by glyph into ASCII art
- **Pixel**: chunky pixels with a film grade, teal in the shadows and warm
  in the highlights, darkening toward the corners

Traffic keeps its lanes and waits at red under lights hung out over the
road on mast arms, with a second light lower down for anyone waiting at the kerb.
Walk the streets, take off over the roofs, open the map and click
anywhere to drop in there, and move the sun an hour at a time to watch the
light change.

The map comes down from OpenStreetMap the first time you visit a city and
stays after that. `procedural` builds an endless invented city that
needs no network at all.

## Controls

- **v**: next view; **n**: other block characters; **p**: wireframe colours
  (and into the wireframe, if you are not there yet)
- **W S** or **up/down**: move; **A D**: step sideways; hold **Shift** to go faster
- **J L** or **left/right**: turn; **I K** or **Home End**: look up and down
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
- `-r NAME`: the characters the cityscape is drawn in
- `-p NAME`: wireframe colours, `tron`, `matrix`, `blueprint`, `amber` or
  `synth`
- `--time HOURS`: start with the sun moved
- `--refresh`: download the map again

## Credits

- Vertex City: [Christopher Davis](https://github.com/tweakyourpc/vertex-city)
- Asciiverse edition: Asciiverse
- Map data: [OpenStreetMap](https://www.openstreetmap.org/copyright)
  contributors, ODbL
- License: MIT
