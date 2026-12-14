**THE GROUND IS STILL SHAKING. SOMETHING CAME UP WITH IT.**

Four runes open the last gate: the Rune of Blood, the Rune of Bone, the Rune of Mind and the Rune of Soul. Each one waits at the end of its own world, worlds that should never have been joined, and every rune you carry out makes the gate hum louder. "Whatever waits behind it has noticed you."

You start in a hall of gates and walk into the dark. Through one, Rats Behind Bars: fifty-odd Chosen with guns and Grave Hounds that bowl you over. Through another, The Feudal Anomaly, where Carcosan Knights hold the halls and Messengers shoot from the air. Moon Rats leap at you on Dismal Shores, Spine Eels nibble in the flooded depths of Dirge of the Depths, Cyberhunters mow down anything that moves in the Rampant Reactor Rage, and Bog Faces swarm through the Will of the Machine. Further on are the Ghastly Greek Gorge, a Steel Forest and a Copper Citadel where eleven Hollows roam the halls. Deathless Cultists pelt you, Biohell Warriors charge, Barrel Fangs lob their grenades, and the Servants of Nyarlathotep send their seeking fire after you around corners. In the Raging Core Cthulhi hurls balls of lava at you, and behind the last gate waits Shoggoth.

Five episodes and twenty-eight levels, every one with its doors, lifts, buttons, traps and secrets. Eight weapons, from the axe by way of the Spike Cannon to the Lightning Gun. Thirteen arenas besides.

It is all drawn in your terminal, two pixels to a character in full colour, at whatever size your window is. Your health, armour and ammunition sit on a status line of real text, and the menus, messages and console are text too, so you can read them at a glance at 80 by 24.

**Find the runes. Keep moving.**

## Controls

- **Arrow keys**: walk and turn; **W A S D**: walk and step sideways, as do **,** and **.**
- **Ctrl**, **F** or **Enter**: fire; **Space**: jump, swim up
- **Shift**: walk slowly (you always run)
- **Page Up** and **Page Down**: look up and down; **End** or **V** looks ahead again
- **1** to **8**: weapons; **Q** or **]**: the next, **[**: the one before
- **Tab**: kills, secrets and time; **P**: pause
- **F6** and **F9**: quick save and load; **Esc**: menu; **F10** or **Ctrl+Q**: quit

Your shots find what you face, so there is little need to aim up or down. It plays best in a terminal that reports key releases, such as Ghostty, kitty, WezTerm or foot.

## Options

- `--no-sound`: play silently
- `--video=sextant`: a finer picture, six pixels to a character; Options, Video, Picture switches it while you play
- Mosaic, in Options, Video, Picture: every character chosen from blocks, sextants and diagonal wedges to fit the picture best, so walls and edges get real slopes

Settings and saved games are kept in `~/.local/state/aftershock`.

## History

In 1996 a small company in Texas released a first-person shooter whose engine drew true three-dimensional worlds in software, pixel by pixel, on an ordinary PC. Three years later id Software gave that engine's source to everyone under the GPL. Kevin Shanahan's TyrQuake kept its software renderer alive and sharp for two decades, and the libretro project made it a core any frontend could drive.

The worlds it drew were never free. In 2019 a group of artists, mappers and programmers set out to change that, and the LibreQuake project built a whole game from nothing: new monsters, new weapons, new sounds, new music and five episodes of new levels, free for anyone to play and share.

In 2026 Raul Dias turned the engine's pictures into characters with OmaQuake. Aftershock takes the last step: the free world in the free engine, in the terminal, with a picture made of half blocks and a status line, menus and messages made of words.

## Credits

- Engine: TyrQuake, Kevin Shanahan and contributors, from id Software's GPL source release; the libretro tyrquake core
- Terminal frontend: Aftershock's own, after OmaQuake by Raul Dias
- World, art, maps, sounds and music: the LibreQuake project and its contributors
- License: GPL-2.0-or-later (the program; GPL-3.0-or-later for a build with chafa), BSD-3-Clause (LibreQuake's art, maps, sounds and music)
