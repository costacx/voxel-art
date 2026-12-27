// vox.js: a world of little cubes. You put cubes in a grid, and each one knows when it arrives, when somebody eats it and when it comes back.
// One unit is one cube. y goes up, x to the right and z comes to the camera.
import * as T from './three.js';
const { sin, cos, PI, max, min, hypot, floor, round, abs } = Math;
let sd = 9; const R = () => { sd = (sd * 16807) % 2147483647; return sd / 2147483647; };
/** Chance, the same every time. Use it to build, never to animate */
export const rnd = (a = 0, b = 1) => a + (b - a) * R(), seed = (n) => { sd = 1 + (n * 7919) % 99991; R(); R(); }, pick = (L) => L[floor(R() * L.length)];
export const world = new T.Scene();
await new FontFace('Cubes', "url('./press-start-2p-latin-400-normal.woff2')").load().then((f) => document.fonts.add(f));
/** Soft hills, from -1 to 1 */
export const noise = (x, y, s = 1) => { const h = (a, b) => { const v = sin(a * 127.1 + b * 311.7 + s * 74.7) * 43758.5453; return v - floor(v); }, i = floor(x), j = floor(y), u = x - i, v = y - j, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v); return 2 * ((h(i, j) * (1 - a) + h(i + 1, j) * a) * (1 - b) + (h(i, j + 1) * (1 - a) + h(i + 1, j + 1) * a) * b) - 1; };

// ---- the material of all the cubes ----
const U = { t: { value: 0 }, glow: { value: 0 } }, NEVER = 999, MOVE = `
attribute vec3 mid; attribute vec4 when; attribute vec2 more; uniform float t; uniform vec3 mouth, from; uniform float style; varying vec2 vE; varying float vG;
vec3 cube(vec3 p){ float b = clamp((t - when.x) / .42, 0., 1.), e = clamp((t - when.y) / .26, 0., 1.), r = clamp((t - when.z) / .5, 0., 1.); vec3 c = mid, o = p - mid; float k = smoothstep(0., .25, b); vec3 q = c;
  if (style < .5) { float u = 1. - b; q.y += (mid.y < .5 ? -34. : 26.) * u * u; } else { float s = b * b * (3. - 2. * b); q = mix(from, c, s) + vec3(sin(when.w * 40.) * 9., 26., cos(when.w * 40.) * 6.) * sin(3.1416 * s) * .8; float a = (1. - s) * (6. + when.w * 9.); o.xy = mat2(cos(a), sin(a), -sin(a), cos(a)) * o.xy; o.xz = mat2(cos(a), sin(a), -sin(a), cos(a)) * o.xz; }
  if (b >= 1.) { float j = clamp((t - when.x - .42) / .2, 0., 1.); if (style < .5 && j < 1.) o.y *= 1. - .3 * sin(j * 3.1416); }
  if (t > when.y) { if (t < when.z) { q = mix(c, mouth, e * e); k = 1. - e * .97; if (e >= 1.) k = 0.; } else { q = c + vec3(0., 9. * (1. - r) * (1. - r), 0.); k = smoothstep(0., .6, r); } }
  return q + o * k; }`, bend = (s, own) => { Object.assign(s.uniforms, U, own); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + MOVE).replace('#include <begin_vertex>', 'vec3 transformed = cube(position); vE = uv2; vG = more.x;').replace('attribute vec2 more;', 'attribute vec2 more; attribute vec2 uv2;'); };
const material = (own) => { const m = new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.82 }); m.onBeforeCompile = (s) => { bend(s, own); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vE; varying float vG; uniform float glow;').replace('#include <color_fragment>', '#include <color_fragment>\nvec2 d = min(vE, 1. - vE); float w = 1. - smoothstep(0., .075, min(d.x, d.y)); diffuseColor.rgb *= 1. - .16 * w; diffuseColor.rgb += .05 * smoothstep(.75, 1., vE.y) * (1. - w);').replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance += diffuseColor.rgb * vG * (.12 + 2.4 * glow);'); }; m.customProgramCacheKey = () => 'cube'; return m; }, shade = (own) => { const m = new T.MeshDepthMaterial({ depthPacking: T.RGBADepthPacking }); m.onBeforeCompile = (s) => bend(s, own); m.customProgramCacheKey = () => 'cubeshade'; return m; };
/** Called by stage.js: the second, and how much the lamps shine */
export const tell = (t, glow) => { U.t.value = t; U.glow.value = glow; };

// ---- the grid ----
const F = [[[1, 0, 0], [0, 1, 0], [0, 0, -1]], [[-1, 0, 0], [0, 1, 0], [0, 0, 1]], [[0, 1, 0], [0, 0, 1], [-1, 0, 0]], [[0, -1, 0], [0, 0, 1], [1, 0, 0]], [[0, 0, 1], [0, 1, 0], [1, 0, 0]], [[0, 0, -1], [0, 1, 0], [-1, 0, 0]]], col = new T.Color();
/** A grid of cubes. o: what a cube can have: at (the second when it arrives), eaten, back, glow */
export const grid = () => { const M = new Map(), key = (x, y, z) => `${x},${y},${z}`, G = {
  has: (x, y, z) => M.has(key(x, y, z)), get: (x, y, z) => M.get(key(x, y, z)), del: (x, y, z) => (M.delete(key(x, y, z)), G), each: (f) => (M.forEach(f), G), size: () => M.size,
  /** One cube. color: a colour, or a list to choose from by chance */
  set(x, y, z, color, o = {}) { M.set(key(x, y, z), { x, y, z, c: Array.isArray(color) ? pick(color) : color, at: -9, eaten: NEVER, back: NEVER, glow: 0, ...o }); return G; },
  /** From a corner: w wide, h tall, d deep */
  box(x, y, z, w, h, d, color, o) { for (let i = 0; i < w; i++) for (let j = 0; j < h; j++) for (let k = 0; k < d; k++) G.set(x + i, y + j, z + k, color, o); return G; },
  ball(x, y, z, r, color, o, flat = 1) { const n = Math.ceil(r); for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) for (let k = -n; k <= n; k++) if (hypot(i, j / flat, k) + 0.35 * R() < r) G.set(x + i, y + j, z + k, color, o); return G; },
  /** Makes the cubes. The ones of the ground come from below, and the others fall. bits: how much the colour changes from one cube to the next. style 1: they fly from one point, .from(x, y, z), and do not fall */
  mesh({ bits = 0.05, style = 0, parent = world, middle = [0, 0, 0] } = {}) { const pos = [], nor = [], colr = [], mid = [], when = [], more = [], uv = [], idx = []; let n = 0; M.forEach((v) => { const near = (d) => { const q = G.get(v.x + d[0], v.y + d[1], v.z + d[2]); return q && q.eaten === NEVER && !(v.at < -1 && q.at >= -1); }; if (F.every(([d]) => near(d))) return; col.set(v.c).offsetHSL(rnd(-0.006, 0.006), 0, rnd(-bits, bits)); const w = R(), cx = v.x - middle[0], cy = v.y - middle[1], cz = v.z - middle[2]; for (const [d, u, r] of F) { if (v.at < -1 && near(d)) continue; const ao = []; for (const [a, b] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const p = [0, 1, 2].map((i) => d[i] * 0.5 + r[i] * a * 0.5 + u[i] * b * 0.5); pos.push(cx + p[0], cy + p[1], cz + p[2]); nor.push(...d); mid.push(cx, cy, cz); when.push(v.at, v.eaten, v.back, w); more.push(v.glow, 0); uv.push((a + 1) / 2, (b + 1) / 2); const q = (i, j) => G.has(v.x + d[0] + r[0] * i + u[0] * j, v.y + d[1] + r[1] * i + u[1] * j, v.z + d[2] + r[2] * i + u[2] * j) ? 1 : 0, s1 = q(a, 0), s2 = q(0, b), s = s1 && s2 ? 0 : 3 - s1 - s2 - q(a, b), k = v.glow ? 1 : [0.5, 0.68, 0.84, 1][s]; ao.push(s); colr.push(col.r * k, col.g * k, col.b * k); } if (ao[0] + ao[2] > ao[1] + ao[3]) idx.push(n, n + 1, n + 2, n, n + 2, n + 3); else idx.push(n + 1, n + 2, n + 3, n + 1, n + 3, n); n += 4; } });
    const g = new T.BufferGeometry(); for (const [k, a, s] of [['position', pos, 3], ['normal', nor, 3], ['color', colr, 3], ['mid', mid, 3], ['when', when, 4], ['more', more, 2], ['uv2', uv, 2]]) g.setAttribute(k, new T.Float32BufferAttribute(a, s)); g.setIndex(idx); const own = { mouth: { value: new T.Vector3() }, from: { value: new T.Vector3() }, style: { value: style } }, m = new T.Mesh(g, material(own)); m.customDepthMaterial = shade(own); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; parent.add(m); m.mouth = (x, y, z) => own.mouth.value.set(x, y, z); m.from = (x, y, z) => own.from.value.set(x, y, z); return m; } }; return G; };
/** An empty part that moves: an arm, a head */
export const group = (x = 0, y = 0, z = 0, parent = world) => { const g = new T.Group(); g.position.set(x, y, z); parent.add(g); return g; };
/** Words of cubes: [[x, y, number of the letter], …], with the middle at (0, 0). Capital letters are 7 tall */
export const letters = (text) => { const c = document.createElement('canvas'); c.width = 8 * text.length + 8; c.height = 16; const g = c.getContext('2d', { willReadFrequently: true }); g.font = '8px Cubes'; g.fillStyle = '#fff'; g.textBaseline = 'top'; g.fillText(text, 0, 2); const d = g.getImageData(0, 0, c.width, c.height).data, L = []; for (let y = 0; y < 16; y++) for (let x = 0; x < c.width; x++) if (d[(y * c.width + x) * 4 + 3] > 127) L.push([x, -y, floor(x / 8)]); const xs = L.map((p) => p[0]), ys = L.map((p) => p[1]), mx = round((min(...xs) + max(...xs)) / 2), my = round((min(...ys) + max(...ys)) / 2); return L.map(([x, y, i]) => [x - mx, y - my, i]); };
/** A cloud that goes by */
export const cloud = (n = 5, s = 1) => { seed(s); const g = grid(); for (let i = 0; i < n; i++) g.ball(round(rnd(-7, 7)), round(rnd(-1, 1)), round(rnd(-2, 2)), rnd(2.4, 4.4), '#ffffff', {}, 0.6); return g.mesh({ bits: 0.012 }); };
/** A lamp in the world. .shine(k) */
export const lamp = (color, power, reach, x, y, z, parent = world) => { const l = new T.PointLight(color, 0, reach, 1.6); l.position.set(x, y, z); parent.add(l); l.shine = (k) => { l.intensity = power * k; }; return l; };
