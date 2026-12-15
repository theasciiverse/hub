**A TERMINAL THEATRE FOR VT100 ANIMATIONS.**

DEC's VT100 came out in 1978, one of the first terminals to understand ANSI
escape codes: codes that move the cursor, erase and draw again. In the 1980s
people used them to make films, one person telling a story a few characters
at a time, by hand. The films went round Usenet as text files, and
textfiles.com kept them.

TheaTTYr plays ninety of them: fireworks over Disneyland's castle, the
opening of The Twilight Zone, a cow that explodes, Christmas cards, the
Enterprise, Bambi meeting Godzilla. Pick one from the list and it plays on an
80x24 screen at the speed of a 19200 baud line, with the VT100's own
line-drawing characters.

## Controls

- **Up** and **Down** (or **j** and **k**): choose a film
- **Enter**: play it
- **Tab**: hide or show the list
- **q** or **Esc**: quit

## Options

From a terminal, `theattyr castle.vt` plays one film straight away, and
`--baud 2400` plays at the speed of a slower line.

## Credits

- TheaTTYr: [Orhun Parmaksız](https://github.com/orhun/theattyr)
- The films: their many authors, among them Don Bertino, GtB Productions,
  Joe Smith, Alan L. Brown, David Rybolt, Chen Lin, Clinton M. James,
  R. L. Samuell, John G. Poupore and Cian O'Kiersey, collected at
  [textfiles.com](http://artscene.textfiles.com/vt100/)
- Asciiverse edition: Asciiverse
- License: MIT or Apache-2.0
