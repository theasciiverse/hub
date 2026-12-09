**SHUFFLE UP AND DEAL. NO LIMIT.**

A thousand chips in front of you, two cards face down, and the blinds at 25 and 50. Peek. Pocket kings? Raise! Seven-two off-suit? Maybe let this one go. Then the flop comes down, three cards for everyone, then the turn, then the river, and every street is another question: check, call, raise to any amount the table can match, or shove the whole stack in and stare them down. Get all-in short and the side pots sort out who wins what at the showdown.

Up to eight computer players sit around the felt, Ada, Bo, Cyd and the rest. They size up their cards against the price of staying in, with a dash of chance in every decision, so you can't read them like a chart. A match is ten hands, and whoever holds the most chips at the end takes it, so one bad beat early on is not the end of the world. Win it back!

- **No-limit Texas Hold'em,** raises to any amount and real side pots
- **Up to eight computer players** who fold the junk and push hard with the goods
- **Two to nine seats,** six to start, and every hand's result laid out on the table

**ALL IN?**

## Controls

- **C**: check or call
- **R**: raise (**1** to **4** stack on a 100, 50, 25 or 10 chip, **[** / **]** nudge it by 10, **Enter** bets, **Esc** takes it back)
- **A**: all in
- **F**: fold
- **Enter**: deal the next hand, when it's yours to deal
- **Esc**, then **Y**: leave the match (your chips are forfeit)
- **Left** / **Right** on the setup screen: how many players; **Enter**: deal; **Q**: quit

## History

tty.cards is Pieczasz's card room, begun in April 2026: type `ssh tty.cards` and you sit down at a table, your SSH key your only ticket in. Crazy Eights was its first game, and poker came the day after the eight's suit picker worked: on 9 June he abstracted the moves so every game could have its own and wrote the tests for poker's rules, and on 10 June the first poker state went in. Hold'em is the hard one to get right, and the commit log shows the care: in late July he corrected incomplete raises, split pots and players leaving mid-hand, and taught the table to run the board out when only one player can still bet.

## Credits

- tty.cards: Pieczasz
  ([github.com/Pieczasz/tty-cards](https://github.com/Pieczasz/tty-cards))
- Asciiverse edition: Asciiverse
- License: MIT
