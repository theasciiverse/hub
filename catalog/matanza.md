**-=> KABOOM ! Vega is destroyed by Orion . . .**

Your ship sits in the middle of the screen, a smear of ASCII art that
turns into a ship the moment it moves. Turn, thrust, let it coast: this
is space, and you keep the speed you build. Letters at the edge of the
screen point to the other ships, each the first letter of its pilot's
name, small while they are far, a capital as they close in, and an
asterisk when they are right on top of you. Then the
dots between you fill with bullets, an asteroid tumbles through, and
someone gets a missile in the wing.

Everything in Matanza is a real picture, rotated through sixty-four
angles and drawn into characters as it flies, four pixels to every
character. Every ship has five lives, and the server keeps count out
loud: "Argh! Orion got you!", "You have lost 3 ships now !", and at the
last, "Vega is sent out of the game."

Play against computer ships here, or open the game to your network:
friends join with Matanza's own **Join a friend**, or with nothing but
`ssh -p 2022` and your address, and each one who joins takes the place
of a computer ship.

## Controls

- **Left**, **Right** (or **h**, **l**): turn
- **Up** (or **k**): thrust; **Down** (or **j**): brake
- **Space**: fire; **b** fires backwards
- **n**: small missile (seven); **m**: missile (two)
- **+**, **-**: zoom in and out
- **[**, **]**: watch the battle from another ship
- **Enter**: say something to everyone
- **w**: who is playing; **z**: your lives, your health and how many are playing
- **p**: pause the universe, for everyone
- **q**: quit (**y** to confirm); **Q** quits at once

At the start, press Enter through the opening, take the name you are
offered or type your own (up to eight letters), and press Enter.

## Options

- `--play`, `--host`, `--join host[:port]`: skip the menu
- `--ships N`: computer ships (3, up to 8)
- `--server`: host on the network without playing

## History

Alejandro Forero Cuervo released Matanza on 4 September 2000, a game of
the Freaks Unidos at bachue.com, written as a literate program in Donald
Knuth's CWEB, and then released it again and again: nine versions in its
first month. Its README called it "THE SLOGAN-LACKING GAME" and
asked you to say it right: *Matanga*. It was played over telnet, one
machine running the server and everyone else typing `telnet yourhost
7993`. "Currently, the only way to play is through telnet. That's
correct, telnet. Everything is rendered to ASCII art. Wonderful, isn't
it?" Help, it admitted, had come only as "simple suggestions", such as
making it possible to brake. It promised computer-controlled ships one
day, and a protocol so programs could fly them. Polkan Alexis Garcia
Rodriguez brought it to Debian in June 2004, and Debian's games team has
kept it building ever since; bachue.com lives on in the
[Wayback Machine](https://web.archive.org/web/20071226080243/http://bachue.com/matanza/).

## Credits

- Matanza: Alejandro Forero Cuervo, Freaks Unidos, 2000 to 2003
- Debian packaging and fixes: Polkan Alexis Garcia Rodriguez, Frank
  Lichtenheld, Peter Pentchev, Bart Martens, Nobuhiro Iwamatsu, Boris
  Pek, Patrice Duroux, Alexandre Detiste and the Debian Games Team
- Asciiverse edition: Asciiverse
- License: GPL-2.0 or later
