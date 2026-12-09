**The whole sky, in a terminal window. No telescope, no clouds.**

It opens over Singapore with the sky exactly as it stands there right
now, every star in its place and the planets strung along their path
wherever tonight finds them, each in its own colour and symbol, Uranus
and Neptune too. The Sun and the Moon take their places, thin braille
lines join the stars into eighty-eight constellations, and the brightest
of them carry their names.

And its clock runs a thousand times fast. The stars wheel from east to
west, planets come up over the horizon, one constellation sets
as the next one rises, and a whole night goes by in under a minute.

None of it is made up. astroterm reads the Yale Bright Star Catalog,
over nine thousand stars, and works out where each one stands from where
you are and what the time is, along with every planet and the Moon, then
draws the sky as you would see it lying on your back: the zenith in the
middle, north at the top, the horizon round the edge.

From a terminal you can stand anywhere and anywhen. Pick from nearly
three thousand cities, or give a latitude and longitude, and turn the
clock to any date: the morning of the Apollo 11 launch over Florida, the
sky the night you were born.

## Controls

- **q**, **Esc** or **Ctrl+C**: quit

## Options

From a terminal: `--city Stockholm` (or `--latitude` and `--longitude`)
sets where you stand, `--datetime 1969-07-16T13:32:00` when, in UTC, and
`--speed` how fast time runs (1 is real time). `--color`,
`--constellations`, `--unicode` and `--braille` are what av starts it
with; `--grid` draws a compass grid, `--metadata` shows the
date, Moon phase, zodiac sign, where you stand and the elapsed time, and `--threshold` lets fainter stars
in. `astroterm --help` lists them all.

## Credits

- astroterm: [Dalton Luce](https://github.com/da-luce/astroterm) and contributors
- Stars: the Yale Bright Star Catalog (Dorrit Hoffleit and Wayne H.
  Warren Jr.), from the [Smithsonian Astrophysical Observatory](http://tdc-www.harvard.edu/catalogs/bsc5.html)
- Star names: the [IAU Working Group on Star Names](https://www.iau.org/public/themes/naming_stars/)
- Constellation figures: [Stellarium](https://github.com/Stellarium/stellarium),
  matched to the catalog with the [HYG Database](https://www.astronexus.com/projects/hyg)
- Cities: [GeoNames](https://www.geonames.org/)
- Planet positions and brightness: [NASA JPL](https://ssd.jpl.nasa.gov/planets/approx_pos.html)
  and Mallama and Hilton's [planetary magnitudes](https://arxiv.org/abs/1808.01973)
- License: MIT
