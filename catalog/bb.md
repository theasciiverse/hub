**AA PRESENTS... BB. A REAL DEMO, MADE OF NOTHING BUT LETTERS.**

The screen fills with a hex dump: "Please wait. Precalculating data". Then two
giant letter Bs fly in from opposite corners, and the boasts arrive one
word at a time: 100 % ANSI C. PORTABLE DEMO. FULL SVGA TEXT MODE.
DEVELOPED UNDER LINUX!!!?

For seven minutes it does not let up. Fire and plasma, tunnels and moiré
patterns, a snowfall, a 3D torus (the credits call it a tyre) turning in
shaded ASCII, a dive through a fractal borrowed from XaoS, and greetings
to Future Crew, Triton, Cascada and, last of all, Microsoft !?! Each of
the four authors gets a portrait and a life story typed out beside it: "1993 - Became a linux extremist",
"1997 - Removed Windows 95 to make space for aalib". "STILL WATCHING BB?"
it asks early on. "GREAT. NOW IT'S A GREAT TIME TO FILL IN YOUR
REGISTRATION CARD." The credits roll past in letters a screen high,
thanking IBM for MDA, "the primary gfx target", and at the end you can
page through the AA project's own story: three goals, the third being to
force IBM to start manufacturing MDA cards again.

It is all drawn by AAlib, the ASCII art library the same people wrote,
with bold and dim for the brightest and darkest parts, and it plays three
Scream Tracker songs by FK underneath.

**Turn the sound up and watch.**

## Controls

- **s** or **Backspace**: on to the next part
- **q** or **Esc**: quit
- In the end text: **Space** or **Down** for the next page, **Up** for
  the one before, **1**, **2** and **3** to change the song

## Options

From a terminal, `bb -loop` plays the demo again and again, `bb 2` starts
at the second half, `bb 3` at the end text, and `bb -nosound` plays it in
silence. `bb --help` lists AAlib's own options, such as `-extended` for
the full character set.

## History

Four friends from Tabor in the Czech Republic made BB in 1997, the AA
project's showcase for AAlib. It started with two old Hercules cards
Jan and Kamil bought as second monitors, and the Linux Texas Users
Group's logo, "nice silly penguin looking like a cowboy", which they
could not live without at boot time. Hercules has no colour graphics, so
Jan wrote a converter overnight that matched the picture against the
font's own letters. Months later he tried it on the fractals of XaoS:
"I found a new way to go..." The four kept polishing BB until 2001.
Debian has carried it since 1998, looked after by Michael Bramer, Uwe Hermann and Axel Beckert, so
it never stopped running.

## Credits

- Filip Kupsa (FK): the music
- Jan Hubicka (HH): AAlib, the intro, fire, greetings, photos, the XaoS
  zoom, the timing system and the outro
- Mojmir Svoboda (MS): the 3D engine
- Kamil Toman (KT): the sound engine and synchronisation, plasma, texts,
  titles, stars and snow
- Debian's patches: Uwe Hermann, Axel Beckert and others
- Asciiverse edition: Asciiverse
- License: GPL-2.0-or-later
