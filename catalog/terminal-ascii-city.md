**A REAL CITY. EVERY BRICK OF IT ASCII.**

You start on a street corner in Midtown Manhattan, the Flatiron behind you
and the Empire State Building somewhere up ahead. Walk. Every building is
the real one from OpenStreetMap, footprint for footprint and storey for
storey, courtyards and all, with shop windows along the ground floor and
the floors of the glass towers banded up their sides. The streets have
their kerbs, lane markings and zebra crossings, lamps stand all along the
pavements, trees line the parks, and ninety cars keep to their lanes and
wait at red. Every junction runs its own lights, a little out of step
with the next, so the whole city never blinks at once.

The sun is where it really is for that city at this hour. Towers throw
long shadows across the avenues, the haze thickens toward the horizon,
the glass mirrors a sky going orange at sunset, and after dark the street
lamps pool their light on the pavement and the windows glow warm against
the night. Press `,` and `.` to roll the sun an hour at a time and watch
the day go by.

Then take off and fly over the roofs. Open the map and click anywhere to
drop in there, or try Tokyo, London, Paris, or any spot on Earth you give
the coordinates of. Every picture is ray traced as you move and sharpens
when you stop, then matched glyph by glyph into ASCII art; press `n` for
block characters or braille instead.

The map comes down from OpenStreetMap the first time you visit a city and
stays after that. `procedural` builds an endless invented city that needs
no network at all.

## Controls

- **W S** or **up/down**: walk; **A D**: step sideways; hold **Shift** to run
- **J L** or **left/right**: turn; **I K** or **Home End**: look up and down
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
- Asciiverse edition: Asciiverse
- Map data: [OpenStreetMap](https://www.openstreetmap.org/copyright)
  contributors, ODbL
- License: MIT
