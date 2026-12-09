**EIGHT BY EIGHT GLITTERING GEMS, AND ONE MORE MOVE IS NEVER ENOUGH.**

Seven kinds of gem glow on a dark board: red squares, blue and purple triangles, yellow diamonds, green pentagons, orange hexagons and white pearls. Swap two neighbours to line up three of a colour and they burst, the gems above tumble down, fresh ones rain in from the top, and if the fall lines up another row the cascade keeps rolling and the points keep climbing.

Line up four and you forge a **flame gem** that blows up everything around it when it goes. Five in a row makes a **hypercube**: swap it with any gem and every gem of that colour vanishes, and two hypercubes swapped together wipe the whole board. Catch an L or a T and you get a **star gem** that fires down its row and its column at once. Fill the bar along the bottom and the gems swirl away through a tunnel of rings and the next level begins.

- **Classic**: play until there are no moves left, then watch the board explode
- **Zen**: the board always finds you another move, so you can play as long as you like
- **A chiptune soundtrack** written for the game, with its own music for the menu, Classic and Zen
- **Saves as you go**: leave in the middle of a game and pick up where you left off

## Controls

- **Arrow keys** or **h j k l**: move the cursor
- **Space** or **Enter**: SWAP mode, then an arrow swaps that way
- **Mouse**: click a gem and drag it onto a neighbour; click the buttons
- **Hint**: puts the cursor on a gem that can move
- **:** opens the command line: `:h` for a hint, `:p zen` or `:p classic` for a new game, `:m` for the menu, `:q` to save and quit, `:q!` to quit without saving

## Options

- `--mute`: play without the music

## History

pastthepixels made the first commit of cmdjewel on 17 December 2023: a few hundred lines of Python and curses, a terminal homage to Bejeweled. By February 2024 the board ended each level in a warp, and the commit says where it came from: "Change warp animation to that from Bejeweled 3". In August 2024 the Python files went and the game started over in Rust. Hypercubes came on 22 August and flame gems a day later. Zen, the board that never runs out of moves, took weeks, and the log tells it: "Zen mode attempt", "give up and brute force it", "Why won't this work", and at last "Fix infinite generation (finally!!!)". On 8 October came "Write some original (and fitting) music".

## Credits

- cmdjewel: pastthepixels, on [itch.io](https://pastthepixels.itch.io/cmdjewel) and [Codeberg](https://codeberg.org/pastthepixels/cmdjewel)
- License: GPL-3.0
