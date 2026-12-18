# Image licences — Video 1: De Beers

**One line per image, written as the image is added. No exceptions.**
An image with no line here does not go in the film. Reconstructing this
later is impossible, and a claim will come.

Format:

    NN-filename.jpg
      Source:  <page URL the file came from>
      Author:  <named creator, or "unknown">
      Licence: <CC0 / CC BY 4.0 / public domain / purchased, licence no.>
      Date:    <date downloaded>
      Notes:   <attribution string required in the description, if any>

---

## Needed by script.film.md

Every slot below is referenced by the script. The film will not build
until each file exists — `film.py check` fails on a missing image, which
is deliberate.

| Slot | File | What it needs to show |
|---|---|---|
| 01 | 01-rough-diamonds.jpg | Uncut rough stones, close, dark background |
| 02 | 02-kimberley-mine.jpg | Historic Kimberley / Big Hole, 19th century |
| 03 | 03-a-diamond-is-forever.jpg | Mid-century diamond advertising, or period press |
| 04 | 04-jwaneng-mine.jpg | A large open-pit diamond mine, aerial |
| 05 | 05-lab-grown-reactor.jpg | CVD or HPHT growth chamber, laboratory |
| 06 | 06-polished-comparison.jpg | Two polished stones side by side |
| 07 | 07-surat-cutting.jpg | A cutting and polishing floor |
| 08 | 08-rough-sorting.jpg | Rough being sorted or graded, tweezers and trays |
| 09 | 09-anglo-results.jpg | **SUPPLIED** — slide 18, the De Beers summary |
| 10 | 10-appendix-slide39.jpg | **SUPPLIED** — slide 39, the per-carat table |
| 11 | 11-botswana-flag.jpg | Botswana — flag, government building or Gaborone |
| 12 | 12-jewellery-counter.jpg | A retail jewellery display case |
| 13 | 13-signet-store.jpg | **Screenshot of the Signet 10-K cover page on sec.gov** |
| 14 | 14-closing-stone.jpg | A stone, quiet and final; or an empty display |
| 15 | 15-venetia-underground.jpg | Underground mining, shaft or decline |
| 16 | 16-mine-capex.jpg | **SUPPLIED** — slide 48, life-extension capex |
| 17 | 17-gaborone.jpg | Gaborone, Botswana |
| 18 | 18-sightholder-boxes.jpg | Sealed parcels, a trading floor, or a vault |

### The safest four

Slots 09, 13 and 16 are **screenshots of public documents**, which carry
far less risk than agency photography and look more credible on screen.
Anglo American's results deck and Signet's SEC filing are both public;
screenshot them and record the URL and date below. Slot 14 can be a card
rather than a photograph if nothing clean is found.

### Where to find the rest, lawfully

- **Wikimedia Commons** — filter by licence, record the author string.
  Categories worth opening: Diamond mining, Kimberley Mine,
  Jwaneng, Diamond cutting, Gaborone.
- **Flickr**, filtered to CC BY or CC0, attribution recorded verbatim.
- **Do not** use press-agency photographs of people or branded storefronts.
  That is where the claims come from.

---

## Recorded licences

<!-- Add each entry here as the file is saved into this folder. -->

### 09-anglo-results.jpg
    Source:  https://www.angloamerican.com/~/media/Files/A/Anglo-American-Group-v9/PLC/documents/ar-2025/2025-results-presentation.pdf
             (slide 18, "De Beers: navigating a challenging diamond market")
    Author:  Anglo American plc
    Licence: NOT public domain. The slide carries "© Anglo American, 2026".
             Used as a direct quotation of a public investor document, for
             comment and criticism. See the note below before publishing.
    Date:    16 December 2026
    Notes:   On screen it is identifiable as Anglo's own slide, which is the point.

### 10-appendix-slide39.jpg
    Source:  same PDF, slide 39, "2025 simplified earnings by Business"
    Author:  Anglo American plc
    Licence: as above — "© Anglo American, 2026", quoted for comment and criticism
    Date:    16 December 2026
    Notes:   This is the table containing the $127 / $86 / $3 / $48 / $(10) per-carat line.

### 16-mine-capex.jpg
    Source:  same PDF, slide 48, "Life extension capex"
    Author:  Anglo American plc
    Licence: as above — "© Anglo American, 2026", quoted for comment and criticism
    Date:    16 December 2026
    Notes:   Contains the Venetia 2048 and Jwaneng 2039 footnotes.

---

## IMPORTANT — read before publishing these three

These three images are **not** openly licensed. They are screenshots of
copyrighted investor slides, reproduced because the film quotes the
figures printed on them.

Showing a short extract of a document you are directly discussing is
ordinary documentary practice, and is the same basis on which news
programmes show a page of a company report. It is **not** the same as a
free licence, and nobody here has given legal advice.

Your options, in order of safety:

1. **Rebuild the two key tables as Varnish data cards** using
   `[card: ...]`. The figures are facts and facts are not copyrightable.
   This removes the question entirely and looks more on-brand.
2. Keep the screenshots, cropped tight to the figures being discussed,
   on screen only while those figures are narrated.
3. Keep them as they are and accept the (small, normal) risk.

Option 1 is what the channel's own rules point to. Option 3 is what most
channels in this lane actually do.
