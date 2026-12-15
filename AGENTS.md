# Low Tide

This checkout is the 2D Sindri game. Read README.md for the controls and
current playable loop. docs/GAME_VISION.md is historical design context.
Keep the camera overhead and the cabin readable as a floor plan. Parent
deck furniture to the deck. Give independently moving parts their own
transforms. Keep asset paths relative to the project root, without a
top-level assets directory.

Check against the engine commit in .sindri-engine. Run the Python tests,
Decay preflight, project check and tests/play.sh before pushing. Check
landscape and portrait captures when changing the interface. Keep
deployment on main and leave the repository name to its owner.
