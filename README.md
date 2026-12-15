# Low Tide

Pilot the Wayfarer across the bed of a vanished sea. Walk around the cabin
while the tracks roll, hunt for salvage at low water, and build a home that
comes with you.

## First voyage

Walk out along the striped ramp on the right. The broken boat just east
of the ramp has a wood crate and a fibre crate. Take each one back aboard
separately. Approach the desk to the left of the rug, open the workbench,
and build a kitchen garden. Pick up ore and scrap for the stove.

Walk north to the brass wheel. Take the helm, raise the throttle, then leave
the wheel to move around the cabin. The throttle stays set. Driving 30 metres
ripens tomatoes. With salt from the flats in the hold, cook them at the stove
for 90 seconds of full traction on soft ground. Brine and cliffs still block
the crawler.

| Action | Keyboard |
| --- | --- |
| Walk, steer, change throttle | WASD or arrows |
| Interact, board, build, leave helm | E or Space |
| Cycle all six workbench plans | Q |
| Drop a crate, confirm discard, close bench | X |
| Keep north up or follow the deck | Tab |

On touchscreens drag to move or steer. Use the contextual buttons to
interact and tap Next to cycle both pages at the workbench. Leaving via
the ramp cuts the throttle. The log gives a bearing back to the crawler.

## Life aboard

- Build a bunk to wait out the flood while stopped. Walk beside it and
  rest during rising, high or ebb tide. Storm lashings protect your cargo.
- Add up to three stern sections, each with four new slots. Extra weight
  slows you down. Upgrade the engine for 35% more power.
- Swim to a golden float in deep water and dive. Follow the guide, collect
  the ore and surface before you run out of air. Carry it home on a float.
- Installed improvements and meals cooked persist in local Sindri saves.
  Starting a new session resets the voyage, position, crop growth, cargo,
  tide and wrecks. There is no hunger penalty or game over.

## Development

Use the Sindri revision in `.sindri-engine`. From this directory run
`sindri project check .`, `decay-lsp --check .`, `python3 -m unittest discover -s tests`
and `tests/play.sh`. The latter drives a fresh headless player through the
opening route and captures the home, workbench, garden and crawler underway.
The Pages workflow builds the browser player and deploys on main only.

The game adapts the 2D Low Tide example in
[vardirhq/sindri-engine](https://github.com/vardirhq/sindri-engine/tree/6d8f03c966929cbc52540219cb0dbc059a49f3f2/games/low-tide).
The new cabin and Basin object illustrations are generated artwork. The
seabed and fixture generators in tools require Pillow. The earlier
[3D experiment](https://github.com/vardirhq/low-tide-3d/tree/081d31c9cd0a6a89f7ab8b921b5f6c69a19e3db5)
is preserved in history.
