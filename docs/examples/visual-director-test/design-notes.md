# Notes on the stills: the London street as it is in the finished film

Looked at before the new design was made. Two stills were given (904, 907). I drew four more moments of the same beat from the project's own code, because the two do not show where it opens or how it ends. "Measured" is `studio/framecheck.py`.

| moment | what I saw first, second, third | what the picture says without words | keeps its job | the one change |
|---|---|---|---|---|
| 899.9 and 901.7, the empty street (drawn by me) | the lamp on the left; the orange windows; the pools on the road | "A foggy old city. Nobody is here." | **No.** The line names two sailors and no sailor is in the shot. In the code the cast is parked 50 m under the road | put the two sailors under the lamp at z -6, .76 m canvas bags beside them, uncovered at 900.8 (**reveal**) |
| 904.0, "He pays them five hundred dollars each" (`before-0904.jpg`) | the lit windows and the red hat band; the broad back in the middle; the empty outstretched hand | "Three men in a street. One of them wants something." | **No.** No money is anywhere in the frame, and the nearest thing to us is a back | 25 gold coins, 34 mm across, landing in a palm at 903.30, in a frame 22 cm high (**metalness**, **weight**) |
| 907.0, "swear an oath of secrecy" (`before-0907.jpg`) | the same three things in the same order; then a stranger in the fog on the left | "The same three men are still standing there." | **No.** Nobody swears. The camera has drifted a few centimetres and nothing else has happened | one right hand raised across the street lamp at 905.88 (**silhouette**, **light change**) |
| 908.6 and 910.4, "sends them out, to one jeweller after another" (drawn by me) | the big orange window; the black hat with the red band; at 910.4 a hand coming up | "They are still talking. Now one of them waves." | **No.** Nobody goes anywhere, and the oath gesture arrives here, on "another", four seconds after "swear" | the pair walks away at 1.5 m a second and enters a shop window's light on "one" and on "another" (**practical light**) |

## The three worst things, from section 8 of the rulebook

**904.0**
1. Hands that hold nothing (10). It is the payment shot and there is no payment.
2. Everything has the same brightness (2 and 3). Measured: range .461 and contrast .127, both under the limit. The navy backs, the road and the brick sit in one grey-brown band, and the only strong light is on windows that have nothing to do with the line.
3. Smooth as plaster (4). The neck and hands have the grain of rough stone.

**907.0**
1. Only the camera moves (11). `--pair` says 61 percent of the frame moved between the two stills. That is the camera and one passer-by; the three men are the same.
2. Light from nowhere (6). The windows are painted orange and throw no light on the pavement, on the glass or on the men in front of them.
3. No range again (2): .460, contrast .128.

## Causes found in the code, so they are not repaired twice

- **The wrong man pays.** `street()` in `places.js` casts the `jeweller` with a hat on as the buyer. At 911 s the same bald man with spectacles is behind the counter. Nobody could follow who is cheating whom.
- **The oath is on the wrong line.** The second sailor's hand is raised only when `s.k===2`, two seconds into line 344. It was meant for line 343.
- **The plaster skin.** No material in `cast.js` has a `kind`, so `dress()` in `surface.js` treats skin, coats and hats as `rough`. This affects every figure built by `person()`, not just this beat.
- **The bare brick.** The London facades carry an `emissiveMap` multiplied by 0. It gives no light and makes `dress()` skip the walls.

## What was already good and should stay
The gas lamps, the coal fog and the dome behind it, the shape of the caps, and the set itself. Nothing here needs a new street.

## Limits of these notes
I judged six stills, not the moving film with its sound. The new blocking was drawn only as a rough test, and I drew it myself, so somebody who has not read the plan should look at the built shots.
