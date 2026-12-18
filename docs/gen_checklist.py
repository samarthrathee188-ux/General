#!/usr/bin/env python3
"""Generate the Varnish build checklist as a self-persisting artifact page.

The published page republishes itself as steps are ticked, so the live
version holds progress this file does not. Never publish this output over a
live page that has ticks in it - patch the live page with edit_version
instead, or read the live state back and seed START_DONE with it.
"""
import html as H
import json
from pathlib import Path

OUT = Path("/home/user/General/docs/varnish-checklist.html")

# (title, meta, [items]) — an item is (text, note_or_None, code_or_None)
PHASES = [
    ("Before you touch YouTube", "~15 min · any device", [
        ("Create a new Gmail for the channel", "Not your personal one. If this is ever sold, transferred or compromised, you want it isolated.", None),
        ("Turn on 2-Step Verification on that account", "Before anything else. A monetised channel is a target.", None),
        ("Save the recovery codes offline", None, None),
        ("Decide where project files live on the laptop", None, "~/varnish/"),
    ]),
    ("Create the channel", "~30 min · laptop", [
        ("Sign in to youtube.com with the new account", None, None),
        ("Create a Brand Account channel", "Not the personal channel tied to your name. A Brand Account can be transferred and can have managers added. A personal channel can do neither.", None),
        ("Set the channel name to Varnish", None, None),
        ("Claim @varnishfilms", "First choice.", None),
        ("…or @varnishdoc", "If the first is taken.", None),
        ("…or @watchvarnish", "Last resort.", None),
        ("Verify the account", "Studio → Settings → Channel → Feature eligibility → intermediate features → verify by phone. Custom thumbnails stay locked until you do this, and every thumbnail decision here assumes you have them.", None),
        ("Confirm custom thumbnails now shows as enabled", None, None),
    ]),
    ("Brand it", "~20 min · laptop · files in clipkit/brand/varnish/", [
        ("Open Studio → Customization → Profile", None, None),
        ("Upload avatar_1024.png as the picture", "Adjust the crop so the V stays centred.", None),
        ("Upload banner_2560x1440.png as the banner", "Check the TV, desktop and mobile previews — the wordmark should be fully visible in all three.", None),
        ("Do NOT upload either _proof file", "They are proofs. YouTube's spec forbids borders and frames on the real file.", None),
        ("Paste the channel description", None, "The shine is the product. Nothing expensive is priced by accident.\n\nDiamonds, gold, watches, handbags, art, wine — somebody built the story\nthat sets the price, and somebody else got rich on it. Some of it is real.\nSome of it is a very good fake.\n\nVarnish takes those apart: how the price was made, who defended it, what\nit actually cost, and who paid.\n\nEvery figure comes from the public record — filings, court documents,\ntrade data — and the sources are listed in every description.\n\nNew film every week.\n\nNot affiliated with any brand or person featured."),
        ("Leave links empty", "A link to nothing costs credibility.", None),
        ("Add a business contact email", "Separate from your login.", None),
        ("Click PUBLISH", "Nothing applies until you do.", None),
        ("Upload watermark_white_480.png as the video watermark", "The white one, not the lacquer one — it reads on both dark and pale footage. Set it to show for the entire video.", None),
    ]),
    ("Settings", "~15 min · laptop", [
        ("Set country of residence", "Settings → Channel → Basic info.", None),
        ("Add a handful of accurate keywords", "diamonds, luxury, documentary, business. Do not keyword-stuff — repetitive metadata is itself a listed spam signal.", None),
        ("Set audience: not made for kids", "Settings → Channel → Advanced settings.", None),
        ("Set upload defaults", "Category, language, and a description template holding your standard sources block.", None),
        ("Hold potentially inappropriate comments for review", "Settings → Community → Defaults.", None),
        ("Confirm only you have access", "Settings → Permissions.", None),
        ("Leave the Earn tab alone", "Nothing to do there until 1,000 subscribers.", None),
    ]),
    ("Tools", "~45 min · laptop", [
        ("Connect the channel to vidIQ", "app.vidiq.com. Unlocks retention, CTR and traffic sources — the numbers that actually teach you something.", None),
        ("Clone the repo and install", None, "cd ~/varnish\ngit clone <this repo> . && cd clipkit\nbash setup.sh\nsource .venv/bin/activate\npython -m pytest tests/ -q      # expect 6 passed"),
        ("Confirm ffmpeg has libass", "Without it, burned captions fail silently and raise no error at all.", "ffmpeg -version | grep enable-libass"),
        ("Install the voice", None, "pip install piper-tts\npython -m piper.download_voices en_US-lessac-medium"),
        ("Generate 60 seconds and listen on headphones", None, 'echo "The first diamond you ever bought was priced by a company that also decided how many diamonds the world would see that year." | piper -m en_US-lessac-medium.onnx -f test.wav'),
        ("Decide: does this voice carry 12 minutes?", "If not, budget £22/month for ElevenLabs Creator — 121k credits is about 7 videos. Claude cannot judge this. You have to.", None),
        ("Run the other two test suites", None, "cd ../studio  && python -m pytest tests/ -q   # 12 passed\ncd ../ytscout && python -m pytest tests/ -q   # 15 passed"),
    ]),
    ("Video #1 research", "2–3 hours · laptop · the lab-grown diamond collapse", [
        ("Create the folder structure", None, "mkdir -p ~/varnish/videos/01-diamond-crash/{images,audio,out}\ncd ~/varnish/videos/01-diamond-crash\ntouch sources.md script.md images/LICENCES.md"),
        ("Pull rough and polished price indices", "Note the publisher and date of every figure.", None),
        ("Pull listed miners' annual reports", "Revenue and volume.", None),
        ("Pull Indian gem & jewellery export data", "Surat volumes and employment.", None),
        ("Pull two or three contemporaneous trade-press reports", "By outlet name and date.", None),
        ("Record every source in sources.md", "claim → URL → author → publication date → date retrieved.", None),
        ("Write down what only you have", "One or two specific, checkable things from your family's side of the trade — what changed in orders, pricing or staffing, and when. Not opinion. Not an unsourceable quote. This is what makes the video unrepeatable.", None),
        ("Count your sources", "Fewer than six independent ones means stop and keep reading.", None),
    ]),
    ("Script", "~90 min · laptop", [
        ("Write 1,600–1,900 words", "10–12 minutes. The diamond-lane winners run short, not the 23-minute business-channel median.", None),
        ("Cold open on the hardest number, inside 25 seconds", "No intro, no logo, no 'hey guys'.", None),
        ("Use AI for synthesis, outline and draft only", "Never to source facts. It produces plausible citations that do not exist, and one fabricated figure in a fraud documentary ends the channel.", None),
        ("Fact-check every claim against sources.md, line by line", "Delete anything you cannot source.", None),
        ("Read it aloud once", "Cut every sentence you stumble on.", None),
        ("Scrub every forward-looking statement", "No 'will', no 'undervalued', no 'you should'. In a synthetic voice, a forward-looking financial claim puts you inside YouTube's AI-personas rule.", None),
        ("Rewrite for a synthetic voice", "Short sentences. Commas where you want a breath. Numbers spelled out — 'thirty billion dollars', not '$30bn'.", None),
    ]),
    ("Produce", "~1 hour · laptop", [
        ("Generate the narration", "About 40 seconds of machine time.", "piper -m en_US-lessac-medium.onnx -f audio/vo.wav < script.txt"),
        ("Listen to the whole thing", "Fix any mangled word in the script and regenerate. It's cheap.", None),
        ("Source 12–20 images", "Safe, in order: public-domain archives, court and regulatory documents, charts you make yourself, properly licensed stock.", None),
        ("For living people, use the public record", "Filings, court documents, price charts — not press photographs. Agency photos are owned and you cannot assume fair dealing.", None),
        ("Record a licence line for every image", "In images/LICENCES.md, as you go. Reconstructing it later is impossible, and a claim will come.", None),
        ("Render", "About 3 minutes of machine time for a 12-minute video.", None),
        ("Watch the whole render on your phone", "Sound off first, then on.", None),
        ("If the script has [gfx:] graphics: check, then re-render", "Add [gfx: stat|ledger|bars|quote|doc | ...] beats where a figure needs to land (worked example: scripts/01-de-beers/script.gfx.film.md). For a doc, run pick-rect on the page image and paste the line it prints. A ledger refuses rows that do not sum to its total. Re-render, then watch: nothing moves while a number is read, red only on the payoff. Added at the end of this phase so existing ticks keep their place.", "python studio/film.py check <script>.film.md\npython studio/film.py pick-rect <page>.jpg --label \"SLIDE 39\"\npython studio/film.py build <script>.film.md --voice ~/varnish/voices/en_US-lessac-medium.onnx"),
    ]),
    ("Package", "~45 min · laptop", [
        ("Build three thumbnail variants", None, 'cd ~/varnish/studio\npython thumb.py ab "The Diamond Crash" "Worth 10% Of 2022" "Nobody Will Say It" \\\n  --brand varnish --bg ../videos/01-diamond-crash/images/hero.jpg'),
        ("Choose on the 168px tile only", "That is how wide a suggested video is on a phone. If you cannot read it there, it has failed, however good it looks large.", None),
        ("Confirm contrast ≥ 4.5:1 and no warnings", None, None),
        ("Write 3–5 title candidates", "The formula, measured from the top five videos of James Jani, MagnatesMedia and fern: 'The' + an absolute or superlative claim + a specific noun, optionally split by a colon. Under ~60 characters.", None),
        ("Score them in vidIQ and pick one", "5 credits each.", None),
        ("Check the video delivers the title in the first minute", "If it does not, change the title. Over-promising is the malicious-clickbait line in the Spam Policy.", None),
    ]),
    ("Upload", "~30 min · laptop", [
        ("Title", "The one you chose.", None),
        ("Description", "First two lines carry the hook — that is all that shows. Then the full source list. This is what separates you from a content farm, and reviewers read descriptions.", None),
        ("Upload the custom thumbnail", None, None),
        ("Create the series playlist, then add the video to it", None, None),
        ("Audience: not made for kids", None, None),
        ("Age restriction: none unless genuinely warranted", None, None),
        ("Tick the altered content / AI disclosure", "You are using synthetic narration. Disclosing does not reduce monetization eligibility. Not disclosing is itself a problem.", None),
        ("Paid promotion: only if there genuinely is one", None, None),
        ("Tags: a handful of accurate ones", "Not a keyword dump.", None),
        ("Category: Education, or News & Politics if it fits better", None, None),
        ("Set the language and upload a caption file", "You already have the transcript.", None),
        ("Put chapter timestamps in the description", None, None),
        ("End screen: subscribe only", "Nothing else on video one.", None),
        ("Schedule it, do not publish instantly", "Upload when you are calm, not at 1am.", None),
    ]),
    ("After publish", "ongoing", [
        ("Do not spam the link anywhere", "Off-platform traffic with no watch time is worse than no traffic.", None),
        ("At 48 hours: read the retention graph", "Where exactly did they leave? That timestamp is your note for the next script.", None),
        ("Read average view duration in minutes", "This is what the 8,000-hour target is made of. Percentage is vanity. Minutes are the business.", None),
        ("Read impressions CTR", "Low CTR with good retention means the thumbnail failed. High CTR with poor retention means the title over-promised.", None),
        ("Read traffic source", "Browse and suggested mean the algorithm is testing you. External only means it is not.", None),
        ("Change ONE thing on the next video", "Changing three teaches you nothing.", None),
    ]),
]

NEVER = [
    "Buy views, subscribers or engagement",
    "Re-upload anyone else's footage or finished video",
    "Make a forward-looking financial claim in a synthetic voice",
    "Publish an image with no licence line",
    "Cover cartels, conflict diamonds or extremism — capped at limited ads",
    "Publish a figure you cannot point to a source for",
]


def e(s):
    return H.escape(s, quote=True)


def build() -> str:
    items_html = []
    ids = []
    n = 0
    for pi, (ptitle, pmeta, items) in enumerate(PHASES):
        rows = []
        pids = []
        for ii, (text, note, code) in enumerate(items):
            iid = f"p{pi}-{ii}"
            ids.append(iid)
            pids.append(iid)
            n += 1
            note_html = f'<p class="note">{e(note)}</p>' if note else ""
            code_html = f'<pre class="code">{e(code)}</pre>' if code else ""
            rows.append(
                f'<li class="item" data-id="{iid}" data-done="0">'
                f'<button class="tick" type="button" aria-pressed="false">'
                f'<span class="box" aria-hidden="true"></span>'
                f'<span class="label">{e(text)}</span></button>'
                f'{note_html}{code_html}</li>'
            )
        items_html.append(
            f'<section class="phase" data-phase="{pi}">'
            f'<header class="phead">'
            f'<div class="pnum">{pi}</div>'
            f'<div class="ptitles"><h2>{e(ptitle)}</h2><p class="pmeta">{e(pmeta)}</p></div>'
            f'<div class="pcount" data-pcount="{pi}">0/{len(items)}</div>'
            f'</header><ul class="items">{"".join(rows)}</ul></section>'
        )

    never_html = "".join(f"<li>{e(x)}</li>" for x in NEVER)
    state = {"done": []}
    state_json = json.dumps(state).replace("<", "\\u003c")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Varnish build checklist</title>
<meta name="claude:search" content="An interactive build checklist for launching a YouTube documentary channel called Varnish. Each step is a button you tap to mark done, and progress is saved and shared across devices. Ten phases run from creating the account through branding, tooling, researching and scripting the first video, to reading the retention graph after publishing. Looks like a dark workshop punch-list with a lacquer-red accent.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;900&display=swap" rel="stylesheet">
<style>
:root {{
  /* Varnish: lacquer red on ink. Layout: single column punch-list, phase-banded. */
  --lacquer:#d81e28;
  --ink:#0d0b0b;
  --paper:#fbf8f6;
  --rule:#e3dcd8;
  --text:#201b1a;
  --muted:#6d615d;
  --code-bg:#f2ece9;
  --done:#1c7a4a;
  color-scheme: light;
}}
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    --paper:#131010; --rule:#2e2726; --text:#f2ebe8; --muted:#9b8c87;
    --code-bg:#1d1817; --lacquer:#ff4a52; --done:#43c88a; color-scheme: dark;
  }}
}}
:root[data-theme="dark"] {{
  --paper:#131010; --rule:#2e2726; --text:#f2ebe8; --muted:#9b8c87;
  --code-bg:#1d1817; --lacquer:#ff4a52; --done:#43c88a; color-scheme: dark;
}}
* {{ box-sizing:border-box; }}
html, body {{ margin:0; }}
body {{
  background:var(--paper); color:var(--text);
  font:400 16px/1.55 Inter, system-ui, -apple-system, "Segoe UI", sans-serif;
  -webkit-font-smoothing:antialiased;
}}
.wrap {{ max-width:780px; margin:0 auto; padding:0 20px 96px; }}

header.top {{ padding:40px 0 20px; }}
.brandrow {{ display:flex; align-items:center; gap:14px; flex-wrap:wrap; }}
.vmark {{
  width:46px; height:46px; flex:0 0 auto; background:var(--lacquer);
  display:grid; place-items:center; border-radius:3px;
}}
.vmark span {{ font-weight:900; font-size:30px; line-height:1; color:#0a0a0a; }}
h1 {{ font-weight:900; font-size:clamp(26px,5vw,38px); letter-spacing:-.02em; margin:0; text-wrap:balance; }}
.sub {{ color:var(--muted); margin:10px 0 0; max-width:62ch; }}

.progress {{ margin:26px 0 8px; }}
.bar {{ height:10px; background:var(--rule); border-radius:999px; overflow:hidden; }}
.fill {{ height:100%; width:0%; background:var(--lacquer); border-radius:999px; transition:width .25s ease; }}
.pstats {{ display:flex; justify-content:space-between; gap:12px; margin-top:8px;
  font-size:13px; color:var(--muted); font-variant-numeric:tabular-nums; }}
.pstats b {{ color:var(--text); font-weight:600; }}
.saving {{ font-size:12px; color:var(--muted); min-height:1.2em; margin-top:4px; }}

.phase {{ border-top:1px solid var(--rule); padding:26px 0 6px; }}
.phead {{ display:flex; align-items:flex-start; gap:14px; margin-bottom:14px; }}
.pnum {{
  flex:0 0 auto; width:30px; height:30px; border-radius:999px; display:grid; place-items:center;
  background:var(--rule); color:var(--muted); font-weight:900; font-size:14px;
  font-variant-numeric:tabular-nums;
}}
.phase[data-complete="1"] .pnum {{ background:var(--done); color:#fff; }}
.ptitles {{ flex:1 1 auto; min-width:0; }}
.phead h2 {{ margin:0; font-size:19px; font-weight:900; letter-spacing:-.01em; text-wrap:balance; }}
.pmeta {{ margin:3px 0 0; font-size:13px; color:var(--muted); }}
.pcount {{ flex:0 0 auto; font-size:13px; color:var(--muted); font-variant-numeric:tabular-nums; padding-top:6px; }}

ul.items {{ list-style:none; margin:0; padding:0; display:flex; flex-direction:column; gap:2px; }}
.item {{ padding:0 0 2px; }}
.tick {{
  display:flex; gap:12px; align-items:flex-start; width:100%; text-align:left;
  background:none; border:0; padding:9px 8px; border-radius:7px; cursor:pointer;
  color:inherit; font:inherit;
}}
.tick:hover {{ background:var(--code-bg); }}
.tick:focus-visible {{ outline:3px solid var(--lacquer); outline-offset:1px; }}
.box {{
  flex:0 0 auto; width:21px; height:21px; margin-top:1px; border-radius:5px;
  border:2px solid var(--muted); position:relative; transition:background .14s, border-color .14s;
}}
.box::after {{
  content:""; position:absolute; left:6px; top:2px; width:5px; height:10px;
  border:solid #fff; border-width:0 2.5px 2.5px 0; transform:rotate(42deg) scale(.5);
  opacity:0; transition:opacity .14s, transform .14s;
}}
.label {{ flex:1 1 auto; min-width:0; }}
.item[data-done="1"] .box {{ background:var(--done); border-color:var(--done); }}
.item[data-done="1"] .box::after {{ opacity:1; transform:rotate(42deg) scale(1); }}
.item[data-done="1"] .label {{ color:var(--muted); text-decoration:line-through; text-decoration-thickness:1px; }}

.note {{ margin:-2px 0 6px; padding-left:49px; font-size:14px; color:var(--muted); max-width:66ch; }}
.code {{
  margin:2px 0 10px 49px; padding:11px 13px; background:var(--code-bg); border-radius:7px;
  border-left:3px solid var(--lacquer); font:400 13px/1.6 ui-monospace, "SF Mono", Menlo, Consolas, monospace;
  overflow-x:auto; white-space:pre; color:var(--text);
}}

.never {{ margin-top:34px; border:2px solid var(--lacquer); border-radius:10px; padding:20px 22px; }}
.never h2 {{ margin:0 0 10px; font-size:17px; font-weight:900; color:var(--lacquer); letter-spacing:.04em; text-transform:uppercase; }}
.never ul {{ margin:0; padding-left:20px; display:flex; flex-direction:column; gap:7px; }}
.never li {{ color:var(--text); }}

.miles {{ margin-top:30px; border-top:1px solid var(--rule); padding-top:22px; }}
.miles h2 {{ font-size:17px; font-weight:900; margin:0 0 12px; }}
table {{ border-collapse:collapse; width:100%; font-size:15px; }}
th, td {{ text-align:left; padding:9px 10px 9px 0; border-bottom:1px solid var(--rule); }}
th {{ color:var(--muted); font-weight:600; font-size:13px; }}
td b {{ font-weight:900; }}
.maths {{ margin-top:14px; color:var(--muted); font-size:14px; max-width:64ch; }}
.maths b {{ color:var(--text); font-variant-numeric:tabular-nums; }}

.reset {{ margin-top:30px; }}
.reset button {{
  font:600 13px Inter, sans-serif; color:var(--muted); background:none;
  border:1px solid var(--rule); border-radius:7px; padding:8px 13px; cursor:pointer;
}}
.reset button:hover {{ color:var(--lacquer); border-color:var(--lacquer); }}
.reset button:focus-visible {{ outline:3px solid var(--lacquer); outline-offset:1px; }}

@media (max-width:420px) {{
  .note, .code {{ padding-left:0; margin-left:0; }}
  .code {{ margin-left:0; }}
}}
@media (prefers-reduced-motion: reduce) {{
  * {{ transition:none !important; animation:none !important; }}
}}
</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <div class="brandrow">
    <div class="vmark"><span>V</span></div>
    <h1>Varnish build checklist</h1>
  </div>
  <p class="sub">Phases 0–4 are setup and happen once. Phases 5–10 are the loop you repeat every video. Tap any step to mark it done — progress saves itself.</p>
  <div class="progress">
    <div class="bar"><div class="fill" id="fill"></div></div>
    <div class="pstats">
      <span><b id="ndone">0</b> of <b>{n}</b> steps</span>
      <span id="phasenote">Now: Before you touch YouTube</span>
    </div>
    <p class="saving" id="saving"></p>
  </div>
</header>

{"".join(items_html)}

<div class="never">
  <h2>Never</h2>
  <ul>{never_html}</ul>
</div>

<div class="miles">
  <h2>Milestones</h2>
  <table>
    <tr><th>Target</th><th>Threshold</th></tr>
    <tr><td>Fan funding, Shopping</td><td>500 subs + 3,000 watch hours (or 3M Shorts views)</td></tr>
    <tr><td><b>Full YPP (ads)</b></td><td><b>1,000 subs + 8,000 watch hours</b> from 1 Feb 2027</td></tr>
  </table>
  <p class="maths">At 12 minutes and 35% retention, 8,000 watch hours is <b>114,286 views</b> — about <b>1,900 views</b> each across 60 videos. That is the number.</p>
</div>

<div class="reset"><button type="button" id="reset">Clear all progress</button></div>
</div>

<script id="state" type="application/json">{state_json}</script>
<script>
(function () {{
  "use strict";
  var PRISTINE = document.documentElement.outerHTML;
  var IDS = {json.dumps(ids)};
  var TOTAL = IDS.length;
  var LS = "varnish-checklist-v1";

  var state = {{ done: [] }};
  try {{
    var raw = document.getElementById("state").textContent;
    var parsed = JSON.parse(raw);
    if (parsed && Array.isArray(parsed.done)) state.done = parsed.done.slice();
  }} catch (err) {{ /* fall through to empty */ }}

  // A local copy makes ticks instant and keeps the page usable if the
  // shared store is unavailable. The published HTML remains the record.
  try {{
    var local = JSON.parse(localStorage.getItem(LS) || "null");
    if (local && Array.isArray(local.done) && local.done.length > state.done.length) {{
      state.done = local.done.filter(function (id) {{ return IDS.indexOf(id) !== -1; }});
    }}
  }} catch (err) {{ /* localStorage may be blocked; ignore */ }}

  var doneSet = Object.create(null);
  state.done.forEach(function (id) {{ doneSet[id] = true; }});

  var fill = document.getElementById("fill");
  var ndone = document.getElementById("ndone");
  var phasenote = document.getElementById("phasenote");
  var saving = document.getElementById("saving");

  function paint() {{
    var count = 0;
    IDS.forEach(function (id) {{ if (doneSet[id]) count++; }});
    ndone.textContent = String(count);
    fill.style.width = (TOTAL ? (count / TOTAL) * 100 : 0).toFixed(1) + "%";

    var firstOpen = null;
    document.querySelectorAll(".phase").forEach(function (ph) {{
      var items = ph.querySelectorAll(".item");
      var d = 0;
      items.forEach(function (el) {{
        var on = !!doneSet[el.getAttribute("data-id")];
        el.setAttribute("data-done", on ? "1" : "0");
        el.querySelector(".tick").setAttribute("aria-pressed", on ? "true" : "false");
        if (on) d++;
      }});
      ph.querySelector(".pcount").textContent = d + "/" + items.length;
      ph.setAttribute("data-complete", d === items.length ? "1" : "0");
      if (firstOpen === null && d < items.length) {{
        firstOpen = ph.querySelector("h2").textContent;
      }}
    }});
    phasenote.textContent = firstOpen ? "Now: " + firstOpen : "Every step complete";
  }}

  function saveLocal() {{
    try {{ localStorage.setItem(LS, JSON.stringify({{ done: Object.keys(doneSet) }})); }}
    catch (err) {{ /* ignore */ }}
  }}

  function buildDoc() {{
    var out = PRISTINE;
    var payload = JSON.stringify({{ done: Object.keys(doneSet) }}).split("<").join("\\\\u003c");
    out = out.replace(
      /(<script id="state" type="application\\/json">)[\\s\\S]*?(<\\/script>)/,
      function (m, a, b) {{ return a + payload + b; }}
    );
    IDS.forEach(function (id) {{
      var re = new RegExp('(data-id="' + id + '" data-done=")[01](")');
      out = out.replace(re, "$1" + (doneSet[id] ? "1" : "0") + "$2");
    }});
    return "<!DOCTYPE html>\\n" + out;
  }}

  var api = null;
  var timer = null;
  var pending = false;

  function flush() {{
    if (!api || !pending) return;
    pending = false;
    saving.textContent = "Saving…";
    api.publish(buildDoc()).then(function () {{
      saving.textContent = "Saved";
    }}).catch(function (err) {{
      var code = err && err.code ? err.code : "";
      if (code === "conflict") {{ saving.textContent = ""; return; }}
      saving.textContent = "Saved on this device only";
    }});
  }}

  function queue() {{
    saveLocal();
    if (!api) {{ saving.textContent = "Saved on this device"; return; }}
    pending = true;
    if (timer) clearTimeout(timer);
    timer = setTimeout(flush, 900);
  }}

  document.querySelectorAll(".item .tick").forEach(function (btn) {{
    btn.addEventListener("click", function () {{
      var id = btn.closest(".item").getAttribute("data-id");
      if (doneSet[id]) delete doneSet[id]; else doneSet[id] = true;
      paint();
      queue();
    }});
  }});

  document.getElementById("reset").addEventListener("click", function () {{
    doneSet = Object.create(null);
    paint();
    queue();
  }});

  paint();

  if (window.claude && typeof window.claude.use === "function") {{
    window.claude.use("artifact").then(function (a) {{
      api = a;
      if (a && pending) flush();
    }}).catch(function () {{ api = null; }});
  }}
}})();
</script>
</body>
</html>
"""


OUT.parent.mkdir(parents=True, exist_ok=True)
doc = build()
OUT.write_text(doc, encoding="utf-8")
total = sum(len(p[2]) for p in PHASES)
print(f"{OUT}  {len(doc):,} bytes  {len(PHASES)} phases  {total} steps")
