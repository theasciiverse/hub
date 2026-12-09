**DON'T TAKE THE QUEEN. OR TAKE EVERYTHING.**

Thirteen cards each, and before the first trick three of them go to a neighbour: left, then right, then across, then hold. Choose well. That queen of spades you just passed on may come straight back to haunt you. The two of clubs leads, you follow suit if you can, and every heart you take costs you a point. The queen costs thirteen.

Unless you dare to take them all. Every heart and the black lady too, and you've shot the moon: the whole hand's points land on the other three instead!

Ada, Bo and Cyd make it hard. They pass you their most dangerous cards, duck under the winning card, and the moment you lead a suit they've run out of, down comes the queen. The match ends when someone reaches 100, and the lowest score wins.

- **Three computer players** who know exactly where the queen should go: to you
- **The full rules:** passing, hearts broken, no points on the first trick, shooting the moon
- **A match to 100,** hand after hand

**WHO'S GOT HER?**

## Controls

- **Left** / **Right** (or **h** / **l**): choose a card
- **Space**: mark a card to pass; **Enter**: pass the three marked
- **Enter**: play a card
- **Enter**: deal the next hand, when it's yours to deal
- **Esc**: leave (asks first in a game)
- **Enter** on the setup screen: deal; **Q**: quit

## History

Pieczasz began tty.cards in April 2026: type `ssh tty.cards` and you sit down at a card table, your SSH key your only ticket in. Hearts joined the room on 8 August, in the same pull request as Uno and Gin Rummy, and for six weeks it had a quiet flaw: the space bar never reached the table, so nobody could mark their three cards by hand, and the 45-second clock passed them for you. His fix on 19 September says so in a comment: the engine's auto-pass "was the only way out of it." Four days later he made a player who runs out of time give up their most dangerous cards instead of their lowest, and that same pass is the one Ada, Bo and Cyd make when they send theirs to you.

## Credits

- tty.cards: Pieczasz
  ([github.com/Pieczasz/tty-cards](https://github.com/Pieczasz/tty-cards)),
  2026
- Asciiverse edition: Asciiverse
- License: MIT
