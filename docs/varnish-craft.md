# Varnish craft rules

Derived from the `director` skill's film grammar (`.claude/skills/director/`)
and adapted to a narrated documentary. These are not preferences. They are
what separates a film that looks directed from one that looks generated, and
they are enforced in `studio/studio/film/graphics.py` wherever code can.

The one-line test, from the source: **cheap animation is what you get when
nobody decided anything — everything moves at one speed, everything is lit the
same, nothing makes a noise.**

## The four tracks

Every beat decides all four before a frame is drawn: **movement, light,
camera, sound.** A beat that decides only one of them is a slide.

## Movement

- **Ease in and ease out.** Nothing in a Varnish film moves at a constant
  speed. A steady rate is allowed only for a real machine — a clock hand, a
  conveyor — and nothing in these films is one.
- **Anticipation.** Before a significant arrival, wind back against it:
  10–15% of the distance, about a third of the entrance's time. The ledger
  total, the hero figure in `stat`, and the top of each bar all take it.
- **Follow-through.** When a body stops, loose parts keep going. The rule
  under a ledger overshoots and settles. The underline on a document runs a
  few pixels past and comes back.
- **Stagger.** Related parts start 0.05–0.15 s apart, never on the same
  frame. Varnish uses **80 ms**.
- **Give big moves time.** If it is over in three frames nobody saw it. A
  count-up is 1.2 s. A ledger assembling is at least 2 s.
- **Nothing moves while a number is being read.** The move happens, then it
  holds, byte-identically.

## Light

- **One bright spot, on the subject. The world around it at least twice as
  dark.** Our frames were flat ink; they now carry a radial falloff centred
  on the focus.
- **The brightest point moves before the story does.** When attention shifts
  to a new element, the light gets there first.
- **A vignette and a trace of grain.** Not a filter — the difference between
  a rendered frame and a photographed one.

## Camera

- **Every move has a reason.** Closer for feeling, wider for scale.
- **One continuous eased move per beat**, with a real change of size.
- **It arrives just after the action, never before it.** A camera that
  anticipates tells the viewer what to expect and kills the reveal.
- **No shake, no wobble, no spin.**

## Sound

- **Every visible move gets a sound that fits the material.** Paper rustles,
  figures tick, a rule draws with a slide.
- **Hits land on the exact frame of contact**, not near it.
- **One quiet bed, and it drops out just before the payoff.** Silence is how
  you make a number land. The ledger total arrives into a hole in the music.
- **The biggest moment is the loudest.**
- **Three to ten sounds per eight seconds.** Pile-ups are noise. A
  documentary that whooshes reads as cheap.

## Story, per film

- **One hero, one change, one payoff about two thirds in.** For video one the
  hero is De Beers, the change is a company that manufactured scarcity being
  written down and sold, and the payoff is minus ten dollars a carat.
- **Frame 0 already shows something worth looking at.** Never open on black,
  never open on a title card.
- **End on a picture people would keep.**

## Colour

- Palette: ink `#0B0A0A`, text `#FFFFFF`, muted `#9B8C87`, lacquer `#D81E28`.
- **Lacquer is the payoff and nothing else.** Not the tallest bar, not a
  quotation mark, not a label. It escalates across a film toward one moment.
  If everything is red, nothing is.

## What the checks cannot see

The `director` skill says it plainly and it applies here: the checks cannot
see taste. Someone has to look at the contact sheet and ask whether a
stranger could say what this is, and name the three cheapest-looking things
in the frame. That is a human step and it does not go away.


---

## The scene, and why most beats should be one

Added 20 December 2026, after the slideshow detector measured the first two
films at 93% stills and flat cards.

The law, from bang-motion's `anti-ppt.md` (MIT):

> One image and one sentence per scene, changing each scene, is still a
> slideshow even if the camera moves.

Its remedy is three things happening at once, and no component here did more
than one of them:

1. **A world that persists** for the length of the beat.
2. **Three to five elements arriving across the beat**, not in its first half
   second.
3. **A camera that moves** through that world.

`scene` does all three:

```
[gfx: scene | src=images/canyon.jpg | crop=0.21,0.13,0.54,0.46 | move=arc
            | e1=0.05 FIGURE $150,000
            | e2=0.30 LINE Valued in New York, June 1872
            | e3=0.52 RULE
            | e4=0.68 NOTE Nobody asked where the stones came from]
```

Each element is `<fraction of the beat> <KIND> <text>`. Fractions must rise,
so the scene builds rather than appearing. `FIGURE` is the display face and
there may be only one, because two large numbers compete. `LINE` is a
sentence, `NOTE` a small muted aside, `RULE` a lacquer line that draws itself.

**Rules the component enforces**, each with a test:

- fewer than two elements is refused, naming it as the slideshow it replaces
- elements must arrive in order, and nothing may arrive in the last tenth
- a beat under four seconds is refused, because the arrivals would overlap
- one `FIGURE` per scene
- text wider than 82% of the frame is refused before a frame is drawn

**The dark pocket.** The left third of the world is darkened under a gradient
so white words read out of it. Without that a word lands on whatever the
photograph happens to have there, and under a moving camera that is a light
rock face half the time. This is measured by a test: the left of the frame
must be darker than the right even when the source picture is brighter on the
left.

**Cost: 0.78 s per second of video** on four cores — twice a flat card, a
fiftieth of WebGL, and it replaces a still *and* a card, so a film that uses
it is cheaper overall.

### How a script should now be shaped

A beat that is one picture and one line should be a `scene`. Keep `statement`
for the two or three moments that genuinely want the frame to themselves, and
`quote`, `doc`, `ledger`, `bars` and `timeline` for what they do. If the
slideshow detector still fires, the script is still a deck.
