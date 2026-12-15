**NINETY FILMS. ONE TERMINAL. NO PIXELS.**

Long before video on the web, people made films for the VT100. One escape
code at a time, by hand, they moved the cursor, drew, erased and drew again,
and the speed of the serial line did the rest. The results went round Usenet
as plain text files: fireworks over Disneyland's castle, the Twilight Zone's
opening, a cow exploding, a Christmas card, the Enterprise, Bambi meeting
Godzilla.

TheaTTYr is the cinema for them. Pick a film from the list and it plays on
a true 80x24 VT100 screen, at the speed of a 19200 baud line, with the
terminal's own line-drawing characters, just as it looked on a DEC terminal
in 1990.

**Dim the lights. The modem is warming up.**

## Controls

- **Up** and **Down** (or **j** and **k**): choose a film
- **Enter**: play it
- **Tab**: hide or show the list
- **q** or **Esc**: leave the theatre

## Options

From a terminal, `theattyr castle.vt` plays one film straight away, and
`--baud 9600` (or 2400, for the full modem experience) plays at the speed of
a slower line.

## Credits

- TheaTTYr: [Orhun Parmaksız](https://github.com/orhun/theattyr)
- The films: their many authors, among them Don Bertino, GtB Productions,
  Joe Smith, Alan L. Brown, David Rybolt, Chen Lin, Clinton M. James,
  R. L. Samuell, John G. Poupore and Cian O'Kiersey, gathered by
  [textfiles.com](http://artscene.textfiles.com/vt100/)
- Asciiverse edition: playback at serial-line speed on a true 80x24 screen,
  the VT100's line-drawing set, a clean exit on SIGTERM
- License: MIT or Apache-2.0
