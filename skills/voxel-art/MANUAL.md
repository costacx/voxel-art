# Mini manual

## 1. Make your first island

Copy the `assets` folder, and replace `scene.js` with this. It is also in `examples/rocket.js`:

```js
// rocket.js: second example. A rocket leaves a very small planet. Copy it over assets/scene.js to see it.
import { run, ease, ramp, sway } from './stage.js';
import { grid, group, cloud, lamp, noise, rnd, seed, pick } from './vox.js';
const { sin, cos, PI, hypot, round, max } = Math, GO = 2.4; seed(3);
const planet = grid(); for (let x = -17; x <= 17; x++) for (let y = -17; y <= 17; y++) for (let z = -17; z <= 17; z++) { const d = hypot(x, y, z), h = 15 + 1.6 * noise(x / 5 + y / 7, z / 5, 4); if (d < h && d > 11) planet.set(x, y, z, noise(x / 6 + 3, (y + z) / 6, 9) > 0.05 ? ['#5fb344', '#6cc04a'] : ['#3a8fe0', '#4a9dea'], { at: 0.1 + 0.03 * (17 - y) }); } planet.box(-5, 14, -5, 11, 3, 11, ['#9aa3b5', '#8b94a6'], { at: 0.9 }); const ball = planet.mesh();
const ship = group(0, 17, 0), g = grid(); for (let y = 0; y < 26; y++) { const r = y < 16 ? 4.4 : 4.4 * (1 - ((y - 16) / 10) ** 1.8); for (let x = -5; x <= 5; x++) for (let z = -5; z <= 5; z++) if (hypot(x, z) < r) g.set(x, y + 3, z, y > 18 ? '#e2493a' : y === 5 || y === 6 ? '#e2493a' : ['#fbf7f0', '#f1ebe2'], { at: 1.1 + y * 0.03 }); } for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) for (let i = 0; i < 4; i++) for (let y = 0; y < 8 - i * 2; y++) g.set(a * (4 + i), y + 1, b * (4 + i), '#ff8a2a', { at: 1.5 }); for (let x = -2; x <= 2; x++) for (let y = 13; y <= 17; y++) if (hypot(x, y - 15) < 2.6) g.set(x, y, 4, '#4fc0ee', { at: 1.7, glow: 0.4 }); g.mesh({ parent: ship });
const fire = Array.from({ length: 46 }, (_, i) => { const q = grid(); q.set(0, 0, 0, i < 18 ? pick(['#ffd43a', '#ff9a2e', '#ff5a3f']) : '#ffffff', { glow: i < 18 ? 1 : 0 }); return { m: q.mesh({ bits: 0 }), a: rnd(0, 7), r: rnd(0.2, 1), l: rnd() }; }), light = lamp('#ff9a40', 900, 40, 0, 16, 0), clouds = [[-24, 30, -20, 1], [26, 46, -26, 2], [-20, 62, -20, 5]].map(([x, y, z, s]) => { const m = cloud(5, s); m.position.set(x, y, z); return m; });
run({ dur: 6, sounds: [...Array.from({ length: 16 }, (_, i) => [0.1 + i * 0.1, 'tile', 0.35]), ...[1.4, 1.75, 2.1].map((s) => [s, 'blip', 0.4]), [GO, 'rocket', 0.9, 3], [GO, 'drum', 1]], act(t, studio) {
  const k = max(0, t - GO), up = 3.2 * k * k + 0.6 * k, shake = k > 0 && k < 1.2 ? 0.25 * sin(t * 90) : 0; ship.position.set(shake, 17 + up, 0); ship.rotation.y = t * 0.3; ball.rotation.y = t * 0.12; fire.forEach(({ m, a, r, l }, i) => { const hot = i < 18, u = (k * (hot ? 3.4 : 0.8) + l) % 1; m.visible = k > 0.02 && (hot || k * 0.8 + l > 1 || u < k); const d = hot ? 2.2 * r * (1 - u) : 4 + 17 * u * r; m.position.set(d * cos(a), hot ? 19 + up - 11 * u : 17.5 + 5 * sin(u * PI) * r, d * sin(a)); m.scale.setScalar(hot ? 2.6 * (1 - u) + 0.2 : 3.6 * sin(PI * u) + 0.1); m.rotation.set(t * 3 + i, t * 2, 0); }); light.position.y = 15 + up; light.shine(k > 0 ? 1 + 0.3 * sin(t * 50) : 0); clouds.forEach((c, i) => { c.position.x += 0; c.rotation.y = 0.1 * sway(t, 9, i); }); studio.night = 0.75 * ease(ramp(t, GO, 3)); studio.shot = { to: [0, 14 + 0.62 * up, 0], turn: 0.4 + 0.12 * t, tilt: 0.26, far: 150 };
} });
```

Look at it: `python3 scripts/capture.py FOLDER sheet 1 2.4 4.2 7.6 13`. Render it: `python3 scripts/capture.py FOLDER video`.

**One unit is one cube.** y goes up, x to the right and z comes to the camera. The top of the grass is at y = 0.5, so things stand from y = 1. Angles are in radians.

## 2. The tools

| Tool | What it does |
|---|---|
| `grid()` | an empty grid |
| `.set(x, y, z, color, o)` `.box(x, y, z, w, h, d, color, o)` `.ball(x, y, z, r, color, o, flat)` | one cube, a box or a ball. `color` can be a list: each cube takes one by chance |
| `o = { at, eaten, back, glow }` | when it arrives, when it goes away, when it comes back, and if it shines at night |
| `.has` `.get` `.del` `.each(f)` | to look at the cubes and change them |
| `.mesh({ bits, style, parent, middle })` | makes them. `style: 1` flies from a point: `.from(x, y, z)` |
| `mesh.mouth(x, y, z)` | where the eaten cubes go |
| `group(x, y, z, parent)` | a part that moves |
| `letters(text)` | the cubes of some words: `[[x, y, letter], …]` |
| `cloud(n, seed)` `lamp(color, power, reach, x, y, z)` | a cloud, and a light with `.shine(k)` |
| `noise(x, y, seed)` | soft hills, from -1 to 1 |

**Camera and sky:** `studio.shot = { to: [0, 8, 0], turn: 0.4, tilt: 0.4, far: 190 }` and `studio.night` from 0 to 1. `run({ skies: [[above, below], [above, below]] })` changes the colours of the day and the night.

**Time:** `sway(t, seconds, late)` swings from -1 to 1 · `ramp(t, start, dur)` and `ease(x)` go from 0 to 1 · `pop(t, start, dur)` goes a little too far · `mix(a, b, k)` goes from one value to another

## 3. An island that builds itself

```js
const land = grid();
for (let x = -12; x <= 12; x++) for (let z = -12; z <= 12; z++) {
  const d = Math.hypot(x, z); if (d > 12) continue;
  for (let y = 0; y > d - 14; y--) land.set(x, y, z, y ? '#a8693c' : ['#6cc04a', '#7ccc52'], { at: 0.3 + d * 0.05 - y * 0.02 });
}
land.mesh();
```

## 4. A bite

Before `.mesh()`: `land.each((c) => { const d = Math.hypot(c.x - 6, c.y, c.z - 6); if (d < 4) { c.eaten = 3 + d * 0.04; c.back = 7; } })`. At second 3 those cubes go to the mouth, and at second 7 they are there again.

## Prompts to copy

**A real estate agency**
> Use the voxel-art skill. Vertical 10-second voxel video: an empty field, and a small house builds itself cube by cube, from the ground to the smoke of the chimney. No prices.

**An online shop**
> Use the voxel-art skill. A voxel truck crosses three islands. In each one a box falls and becomes something different.

**A museum**
> Use the voxel-art skill. A pyramid takes itself apart in layers, and inside there is one golden cube that shines.

**A game studio**
> Use the voxel-art skill. A dragon of 3000 cubes sleeps. One cube falls on its nose.

**A still**
> Use the voxel-art skill. One vertical voxel picture: a tiny ramen bar at night on its own floating island, with rain and a red lamp. No words.

To correct a result, name the piece and the change: "It looks like a video game that exists":: Change the colours of the earth and the grass, the size of the character and the shape of the trees. Never use its textures.
"Too much noise":: `bits: 0.02`, and two tones in place of three.
"I want smaller cubes":: Put more cubes, and move the camera away. Do not mix sizes.
"The face is not clear":: Bigger eyes, on a dark front.
"Make it warmer":: `skies` with orange and pink, and `studio.night` at 0.3.
"It builds too slowly":: A smaller number next to the distance in `at`..

## If it does not look right

| You see | Do this |
|---|---|
| Black page| Open it from a server, not as a file. The capture script does this. |
| Nothing arrives| `at` is in seconds. Without it, the cube was always there. |
| A hole shows nothing below| There are no cubes there. Fill the land three cubes deep. |
| A part turns round a strange point| Change `middle` in its mesh: it is the cube that stays still. |
| It is slow| Leave the land empty inside. Nobody sees it. |
