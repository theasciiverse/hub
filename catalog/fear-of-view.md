**WHAT YOU CANNOT SEE IS NOT THERE. IT IS BEING MADE AGAIN.**

Fear of View is played on a tiny board, five cells by five, walled in by box lines. Everything in your line of sight holds still. Everything behind you, behind a wall, round a corner, is thrown away and built afresh the moment you stop looking at it: new walls, new treasure, new monsters. Turn your back on a dead end and it may be a corridor when you look again. Turn your back on an empty room and something may be standing in it.

That is the whole fight. You have no sword. You win by managing what you see: keep a threat in view to know where it stands, look away to let the board forget it, and turn a blocked room into an open one by glancing elsewhere at the right moment. A wall you see is a wall you can trust; a wall you do not is a guess.

Each level hides a way out on its border, held shut by a seal. "You must break the seal, despite the consequences," says the hint, and it means it: break it and everything after gets harder, while the longer a round goes on, the more you feel the walls closing in. Four kinds of monster hunt you, each with a stronger form: the calm one, whose touch hurts least; the ghost, that walks through walls; the clever one, that plans its route and only ever steps where you can see it; and the fast one, that gets two moves to your one. Gather treasure for score, gems that grant powers, and tools that bend vision your way:

- **A camera** you set down to keep one corner watched while you walk away
- **An orb** that rolls off and sees for you, an **umbrella** and a **tent** that put up walls of your own, a **flash** that lights every cell at once, a **balloon**, a **cloak**, **spray paint**
- **Eight powers** from gems: Heal, Dazzle, Smoke, Haste, Teleport, Ghost, Foresight, and Undo, which works even after death
- **Junk** to salvage into equipment: a bag, a charm, a hook, a key, a siphon

A run is a handful of tense minutes. Seven lives, rounds of lettered levels, a highscore table with the average of your last ten games beside it, and short hints that teach you as you go.

**Keep your eyes on what matters. Look away from what does not.**

## Controls

- **Arrow keys**, **WASD** or **HJKL**: move
- **1** to **8**, then a direction: use the item in that slot
- **0**: use your power
- **Space**: continue; **T**: turn the hints off
- **-**: plain ASCII instead of box lines
- **R**: recent scores in the highscore table
- **Q** or **Esc**: quit (the game is kept and resumes next time)

## Options

- `--dvorak`: Dvorak roguelike keys (htns)
- `--username NAME`: your name in the highscore table
- `--ascii`: start in plain ASCII

## History

Martin Bays, the maker of the puzzle-design game Intricacy, released Fear of View in August 2025, a little game "about manipulating vision", and anyone can play it on his sshgames server with `ssh fov@sshgames.thegonz.net` and the password `fov`. Two days after the first release a fix came in for newer Haskell compilers ("Thanks Francesco Ariis") and for the WASD keys. A year later he reworked it: four monster types, each with an upgrade, walls you see independently of the cells, difficulty that rises when you break an exit's seal rather than when you leave, seven lives, an Undo that works even after death, and more box-drawing characters "for prettiness".

## Credits

- Fear of View: [Martin Bays](https://mbays.sdf.org/fov/) ([itch.io](https://zugz.itch.io/fear-of-view))
- License: AGPL-3.0-or-later
