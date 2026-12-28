# Voxel Art

**A voxel art skill for AI agents.** A world of little cubes that floats in the sky: grass, earth, stone, trees, a house with light in its windows. Each cube knows when it arrives, when somebody eats it and when it comes back, so a world can build itself, break and turn into words. With soft shadows in each corner, day and night. All in code: no image generator and no footage.

<p align="center"><a href="https://skillshubmcp.com/en/skill/videos/"><img src="https://raw.githubusercontent.com/costacx/claymation/main/media/skillshub-videos-en.jpg" width="800" alt="SkillsHub MCP: Claude skills for making videos. Styles, skills and tools to create, animate and edit"></a></p>

<p align="center"><b>Looking for many more styles?</b> Visit <a href="https://skillshubmcp.com/en/skill/videos/">SkillsHub MCP</a>: visual styles, skills and tools to create, animate and edit videos with Claude, each one with its own page.</p>

<p align="center"><img src="media/demo.webp" width="300" alt="A robot of cubes falls on one cube of earth and stamps. An island builds itself round it, with a mountain, trees and a house. A sheep eats the island piece by piece, swells, and burps the signature in cubes of colour"></p>

<p align="center"><a href="media/demo.mp4">Watch the full video with sound</a></p>

<p align="center"><img src="media/storyboard.jpg" width="800" alt="Ten frames of the example video"></p>

The storyboard reads from left to right, top row first. A robot falls on the only cube of the world, and stamps. Earth comes from below and trees fall from above, until there is an island with a mountain, a pond and a house. In the second row a sheep arrives, and it is hungry: it eats a tree, the grass and the ground, and each time it is bigger. The robot touches it with one hand. The sheep burps, and all the cubes fly out and become the signature. At night the island is whole again.

## Install

```bash
npx skills add costacx/voxel-art
```

Or copy `skills/voxel-art/` into your agent's skills folder. In the Claude app, zip that folder and upload it as a skill.

## Ask for it

> Use the voxel-art skill. Vertical 10-second voxel video: an empty field, and a small house builds itself cube by cube, from the ground to the smoke of the chimney. No prices.

> Use the voxel-art skill. A voxel truck crosses three islands. In each one a box falls and becomes something different.

More prompts, and a step-by-step guide, in the [mini manual](skills/voxel-art/MANUAL.md).

## What it does

- **A grid of cubes:** boxes, balls, hills, or one by one, with small changes of colour.
- **Soft shadows in the corners** and a thin edge, so each cube is clear.
- **Each cube has its own clock:** when it arrives, when it is eaten, and when it comes back.
- **Worlds that build themselves,** from below or from above, in a wave.
- **Cubes that fly** from one point and become words.
- **Characters with parts** that turn: heads, arms, legs.
- **Day and night,** with stars, lamps and windows with light.
- **Tens of thousands of cubes** in one picture.
- **MP4 export** in any size, with square sounds, taps and falling tiles.

## Frames

| | | |
|---|---|---|
| ![The island is ready](media/frame-1.jpg) | ![The sheep has eaten too much](media/frame-2.jpg) | ![Night, and the words that it had inside](media/frame-3.jpg) |

## A second example

![Five frames of a small planet of cubes that builds itself and a red and white rocket that leaves it](media/example-2.jpg)

A planet that builds itself in one second, and a rocket that leaves it with fire and smoke of cubes. The scene is in [`examples/rocket.js`](skills/voxel-art/examples/rocket.js), and the manual explains it.

## Try it without an agent

You need Python, Chrome and ffmpeg.

```bash
pip install -r skills/voxel-art/scripts/requirements.txt
python3 skills/voxel-art/scripts/capture.py skills/voxel-art/assets sheet   # contact sheet
python3 skills/voxel-art/scripts/capture.py skills/voxel-art/assets video   # 1080x1920 MP4
```

To play it live, without sound, run `python3 -m http.server -d skills/voxel-art/assets` and open `http://localhost:8000`.

## More animation skills

| Skill | Look |
|---|---|
| [claymation](https://github.com/costacx/claymation) | plasticine sculpted by hand, fingerprints included |
| [cubism](https://github.com/costacx/cubism) | front and profile at once, in bold colour planes |
| [linocut](https://github.com/costacx/linocut) | white cuts carved into black ink |
| [pixel-art](https://github.com/costacx/pixel-art) | a true 180x320 grid, dithering and sprites |
| [needle-felting](https://github.com/costacx/needle-felting) | soft wool, fuzzy edges and felt leaves |
| [cardboard](https://github.com/costacx/cardboard) | boxes, tape and corrugated edges in 3D |
| [wooden-puppets](https://github.com/costacx/wooden-puppets) | carved blocks, chipped paint and twisted cord |
| [embroidery](https://github.com/costacx/embroidery) | satin stitch, frayed patches and a needle that sews |
| [cutout](https://github.com/costacx/cutout) | magazine cuttings, halftone dots and ransom-note letters |
| [origami](https://github.com/costacx/origami) | sheets that really fold, cranes and pleated forests |
| [surrealism](https://github.com/costacx/surrealism) | melting shapes, impossible objects and old varnish |
| [post-impressionism](https://github.com/costacx/post-impressionism) | thick strokes that follow a current, painted live |
| [pop-art](https://github.com/costacx/pop-art) | thick ink, dot screens and a big "POW!" |
| [bauhaus](https://github.com/costacx/bauhaus) | circles, squares and triangles that build a poster |
| [ukiyo-e](https://github.com/costacx/ukiyo-e) | a Japanese print, made colour by colour, that comes alive |
| [rubber-hose](https://github.com/costacx/rubber-hose) | a 1930s cartoon, with its worn film and its own band |
| [watercolor](https://github.com/costacx/watercolor) | a storybook page that takes colour where drops fall |
| [charcoal](https://github.com/costacx/charcoal) | a raw drawing that remembers every former pose |
| [shadow-puppetry](https://github.com/costacx/shadow-puppetry) | leather lace, a trembling flame and soft shadows |
| [german-expressionism](https://github.com/costacx/german-expressionism) | crooked painted streets and a shadow with its own will |
| [sand-animation](https://github.com/costacx/sand-animation) | sand on a lit glass, drawn and swept by a hand |
| [miniature-diorama](https://github.com/costacx/miniature-diorama) | a tiny painted town on a table, under a macro lens |
| [stained-glass](https://github.com/costacx/stained-glass) | coloured glass, lead and a sun that rises behind |
| [mosaic](https://github.com/costacx/mosaic) | small stones that fly in and make a picture |
| [chalkboard](https://github.com/costacx/chalkboard) | chalk, dust and a duster that never cleans well |
| [flipbook](https://github.com/costacx/flipbook) | pencil drawings on paper that a thumb makes run |
| [low-poly](https://github.com/costacx/low-poly) | a faceted world of flat triangles and clean light |
| [kinetic-typography](https://github.com/costacx/kinetic-typography) | words that act what they say |
| [oil-painting](https://github.com/costacx/oil-painting) | thick paint, canvas and a visible brush |
| [ink-wash](https://github.com/costacx/ink-wash) | black ink that spreads on wet rice paper |
| [psychedelic](https://github.com/costacx/psychedelic) | melting posters, liquid letters and colours that vibrate |
| [blacklight](https://github.com/costacx/blacklight) | fluorescent paint that only glows in the dark |
| [steampunk-puppetry](https://github.com/costacx/steampunk-puppetry) | brass, gears, steam and strings |
| [pointillism](https://github.com/costacx/pointillism) | thousands of dots that mix in your eye |
| [art-nouveau](https://github.com/costacx/art-nouveau) | whiplash lines, flowers and golden halos |
| [paper-quilling](https://github.com/costacx/paper-quilling) | rolled strips of paper standing on their edge |

They install the same way: `npx skills add costacx/<name>`.

## Credits

Made by Ricardo Xalma, [CostaCX](https://costacx.com).

MIT licensed. See [NOTICE](NOTICE.md) for three.js, the font and the CostaCX brand.

## ¿Hablas español?

<p align="center"><a href="https://skillshubmcp.com/skill/videos/"><img src="https://raw.githubusercontent.com/costacx/claymation/main/media/skillshub-videos-es.jpg" width="800" alt="SkillsHub MCP: skills de Claude para hacer vídeos. Estilos, skills y herramientas para crear, animar y editar"></a></p>

<p align="center"><b>¿Buscas muchos más estilos?</b> Entra en <a href="https://skillshubmcp.com/skill/videos/">SkillsHub MCP</a>: estilos visuales, skills y herramientas para crear, animar y editar vídeos con Claude, cada uno con su ficha.</p>
