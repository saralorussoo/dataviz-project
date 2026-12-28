# Exercise 9 · An alternative output

Sara Lo Russo · 28 December 2026 · Project work: «Meteorites are found where they are easy to find»

**Output.** An article on a web page with the same title: <https://saralorussoo.github.io/dataviz-project/exercises/09-alternative-output/> (online with GitHub Pages). The file is [`index.html`](index.html), in this folder; to read it without the online page, download the whole folder (it needs the files next to it) and open it in a browser.

## 1. Audience and form
Audience: the one of my communication plan (Exercise 10), adults who are passionate about space and read about meteorites online, on a phone or a computer, in their free time, with no training in statistics.

Form: an article on a web page, the form I chose in that plan, because my readers are already online and the map that fascinates them stays at the centre. The reader follows a set order that I control: the map first, then climates, then people nearby. Those who want to explore can choose the group of meteorites on the map, switch from each animated chart to the original one, open the descriptions in words, and find the country check and my repository at the end.

Style: I asked for a younger and more eye-catching page than the first version, which was plain and white, and gave https://www.turionspace.com as inspiration. Claude proposed the design (dark space, purple light, floating rocks) and I approved it. Why: my audience is made of adults, but I think that a more unusual page catches their attention even more. It is eye-catching and still easy to read, like an abstract. No text, image, logo or code comes from that site.

The page keeps a headline, an introduction and the context. It uses the same data and results as the PDF, and no number changed. Some percentages are also said in simpler words («about 1 in 40», «two out of three»). The charts are redrawn for the page (animated, readable on a phone, lighter colours on a dark background). A switch above each of them, which was my idea, shows the original chart, made with Datawrapper or Python.

## 2. Sources and licences
- Meteoritical Bulletin Database, The Meteoritical Society, extracted 16 December 2026: no licence stated; written permission of the database editor (`permissions/`).
- Köppen-Geiger map 1991–2020, Beck et al. (2023): the page says CC BY 4.0 but links to CC BY-NC 4.0; I follow the stricter one.
- GHSL population grid 2025 (R2023A), European Commission, JRC: CC BY 4.0 (to be confirmed on the official page, see `sources/README.md`).
- Natural Earth: public domain.
- Fonts Unbounded and Figtree: SIL Open Font License 1.1 (texts in `fonts/`).

Licence of this output: CC BY-NC 4.0, written at the end of the page. It is the licence of my project work, and it is compatible with the sources: non-commercial, with credit to each of them. The two fonts keep their own licence.

## 3. Tools and AI
- Original charts: Datawrapper and Python, the final versions of my project work.
- Page: HTML, CSS and JavaScript, with no external libraries. [`make_map_data.py`](make_map_data.py) prepares the points of the maps from `transformations/`.
- Claude (Anthropic, Claude Opus 5.6), 28 December 2026, wrote the English text of the article from the texts and results of my project, the code of the page and of the redrawn charts, and this note. It also designed the page. I read the text and accepted it, asked for a younger style and gave the model site, approved the design, asked for the switch and judged the colours. Allowed (Present phase).
- Restricted: Claude read my data files to redraw the two maps. Why: the points had to be prepared for the page. The groups are counted again by the script and are the same as in my project: 1,273 and 51,185 on the first map, 32 and 50 on the second.
- Images generated with AI: the floating rocks, drawn by code written by Claude. They are imaginary, and the page says so, with the name of the tool. Allowed.
- No voice, video or music.

## Accessibility
- Colour-blindness: simulated by Claude on the animated charts with the method of Exercise 11 (DaltonLens, Machado et al. 2009, and greyscale). My judgement on the [result](evidence/web-article_colourblind-check.png): the groups can be told apart; a little less in greyscale, as usual, but it is fine.
- Contrast: computed by Claude from the colour codes, not measured with WebAIM: from 3.0:1 to 14.4:1 for the colours of the data on their panel (threshold 3:1), at least 6.4:1 for the text (threshold 4.5:1).
- Movement: a button stops the rocks, and readers who ask their device for less motion see a still page.
- Every chart has an alternative text and a description in words.
