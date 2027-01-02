# What we can already draw, and what has to be built
Checked 2 January 2027, before the script, so that the plan leans on what exists. By file and function names; only what is marked "seen" was looked at as a picture.

| The film needs | We have | To build |
|---|---|---|
| Open sea, sky, weather | `studio/scene3d/film/water.js` (wave spectrum, clouds lit from the sun), `murk.js` | nothing; about 2 to 2.6 s a frame, twice the usual |
| Seven ships, a harbour | `sea.js` and film three's `fair3.js` have boats of other times | a Bronze Age ship, one good one, used at three distances; quays, jars, ingots |
| Fire, smoke, ash | torches and lamps (`cairo_night.js`, `room_names.js`), smoke (`places.js`), sparks (`stage.js`, `front`) | a burning building, seen from inside a room; ash settling. The costliest single thing |
| A clay tablet, close | `surface.js`, `clay.js`, `fingers.js`, `hands.js` | the tablet itself. Its signs are traced from a picture we may use, never invented (lesson 46) |
| One map all through | `desk.js`, film three's `books_kit.js`; for craft, `~/varnish/explainer-video/styles/` (`ancient-civ-mapboard`, `rise-fall-map-essay`, `spotlight-map-flyover`): study the code, do not ship its looks | our own map: a dark clay table, routes that glow, places that go out |
| People, faces, crowds | `cast.js`, `face.js`, film three's `crew.js`, `fair3.js`, `folk1818.js` | clothes and hair of the time; ox carts with families |
| Desert, temple, cliffs | `desert.js`, film three's `giza_*.js`, `palm.js` | Medinet Habu's wall, the workmen's village |
| Mountains, a walled city | `places.js`, `yard.js` | Hattusa's gate and grain pits; Ugarit's streets, drawn once and used day, night and burning |
| Mud cores, a cave stone, a wreck | `floor.js`, `deep.js` (sea floor, seen in film two), `bore.js` | the core, the stalagmite cut open, ingots on the sea bed |

**So the plan should come back to few places, each in several states** (Ugarit by day, by night, burning, empty; the same map, lit and going out), and not open a new one for every line. Each place costs hours to build and minutes to use again.

## The look, asked for by the owner on 2 January 2027
The owner sent a film as inspiration: ideas only, no copying, and better. **Read `docs/studies/painted-borders.md` before the production prompt and before the design sheet**; its table says, idea by idea, how ours goes further. In one line: that film is about four fifths map and has nobody in it, so ours uses the map only as the road to a place, and then stands in the room.
