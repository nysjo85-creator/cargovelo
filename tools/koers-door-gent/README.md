# Koers door Gent: sources of the open city

The live page `game/open/index.html` is generated from the files here. Don't edit it by hand.

- `bron/game.js`: the open-city game (map, traffic, orders, controls)
- `bron/map.json`: the compressed street map, made with `bron/mk.py`. Map data © OpenStreetMap contributors (ODbL)
- `bron/asm.py`: joins the game with the page and shared code of `basis.html`
- `basis.html`: copy of the route version (`game/index.html`)
- `modes.js`: the modes (Shift, Alleycat, Fietsdief, Verhuis, Straat dicht) and the hospital ambulances
- `build.py`: hooks `modes.js` into `game.js` and writes `index.html`

## Update the game

1. Edit `modes.js` or `bron/game.js`.
2. Run `python3 build.py`. If a hook no longer fits, it stops and shows which line.
3. Test the new `index.html` in a browser.
4. Copy it to `game/open/index.html` and commit it together with the sources.
