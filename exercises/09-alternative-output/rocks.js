/* The floating rocks behind the article: drawn with WebGL, no library.
   Imaginary rocks, not real meteorites. If WebGL is missing the page simply has no rocks. */
{
const canvas = document.getElementById('rocks');
const gl = canvas.getContext('webgl', {alpha: true, antialias: true, premultipliedAlpha: true});
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const button = document.getElementById('motion');

/* smooth 3D noise, used for the shape */
const hash = (x, y, z, s) => { const n = Math.sin(x * 127.1 + y * 311.7 + z * 74.7 + s * 53.3) * 43758.5453; return n - Math.floor(n); };
const mix = (a, b, t) => a + (b - a) * t, ease = t => t * t * (3 - 2 * t);
const noise = (x, y, z, s) => {
  const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z), u = ease(x - X), v = ease(y - Y), w = ease(z - Z);
  const c = (i, j, k) => hash(X + i, Y + j, Z + k, s);
  return mix(mix(mix(c(0,0,0), c(1,0,0), u), mix(c(0,1,0), c(1,1,0), u), v), mix(mix(c(0,0,1), c(1,0,1), u), mix(c(0,1,1), c(1,1,1), u), v), w) * 2 - 1;
};

/* one rock: a sphere pushed in and out by noise, with craters */
const makeRock = seed => {
  const R = 72, C = 144, pos = [], idx = [];
  const craters = Array.from({length: 16}, (_, i) => {
    const z = hash(i, 1, 2, seed) * 2 - 1, a = hash(i, 3, 4, seed) * 6.283, r = Math.sqrt(1 - z * z);
    return [r * Math.cos(a), z, r * Math.sin(a), .12 + .3 * hash(i, 5, 6, seed) ** 2];
  });
  for (let i = 0; i <= R; i++) for (let j = 0; j <= C; j++) {
    const a = Math.PI * i / R, b = 2 * Math.PI * (j % C) / C;
    const x = Math.sin(a) * Math.cos(b), y = Math.cos(a), z = Math.sin(a) * Math.sin(b);
    let h = 1 + .3 * noise(x * 1.3 + 9, y * 1.3 + 9, z * 1.3 + 9, seed) + .13 * noise(x * 3 + 9, y * 3 + 9, z * 3 + 9, seed) + .045 * noise(x * 7 + 9, y * 7 + 9, z * 7 + 9, seed);
    for (const [cx, cy, cz, cr] of craters) {
      const d = Math.hypot(x - cx, y - cy, z - cz) / cr;
      if (d < 1) h -= cr * .32 * (1 - d * d); else if (d < 1.35) h += cr * .06 * Math.sin((d - 1) / .35 * Math.PI);
    }
    pos.push(x * h * 1.12, y * h * .88, z * h);
  }
  const W = C + 1, nor = new Float32Array(pos.length);
  for (let i = 0; i < R; i++) for (let j = 0; j < C; j++) { const p = i * W + j; idx.push(p, p + 1, p + W, p + 1, p + W + 1, p + W); }
  for (let t = 0; t < idx.length; t += 3) {
    const [a, b, c] = [idx[t] * 3, idx[t + 1] * 3, idx[t + 2] * 3];
    const ux = pos[b] - pos[a], uy = pos[b + 1] - pos[a + 1], uz = pos[b + 2] - pos[a + 2];
    const vx = pos[c] - pos[a], vy = pos[c + 1] - pos[a + 1], vz = pos[c + 2] - pos[a + 2];
    const n = [uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx];
    for (const q of [a, b, c]) for (let k = 0; k < 3; k++) nor[q + k] += n[k];
  }
  for (let i = 0; i <= R; i++) { /* close the seam */
    const a = i * W * 3, b = (i * W + C) * 3;
    for (let k = 0; k < 3; k++) nor[a + k] = nor[b + k] = nor[a + k] + nor[b + k];
  }
  const buffer = (type, data) => { const b = gl.createBuffer(); gl.bindBuffer(type, b); gl.bufferData(type, data, gl.STATIC_DRAW); return b; };
  return {pos: buffer(gl.ARRAY_BUFFER, new Float32Array(pos)), nor: buffer(gl.ARRAY_BUFFER, nor), idx: buffer(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(idx)), n: idx.length};
};

const VERT = `attribute vec3 p, n; uniform mat3 rot; uniform vec4 place; uniform float aspect; varying vec3 vn, vp, lp;
void main(){ vec3 q = rot * p; vn = rot * n; vp = q; lp = p; gl_Position = vec4(place.x + q.x * place.z / aspect, place.y + q.y * place.z, -q.z * .4, 1.); }`;
const FRAG = `precision highp float; varying vec3 vn, vp, lp; uniform float dim;
float h(vec3 p){ p = fract(p * .3183 + .1); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float ns(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3. - 2. * f);
 return mix(mix(mix(h(i), h(i + vec3(1,0,0)), f.x), mix(h(i + vec3(0,1,0)), h(i + vec3(1,1,0)), f.x), f.y), mix(mix(h(i + vec3(0,0,1)), h(i + vec3(1,0,1)), f.x), mix(h(i + vec3(0,1,1)), h(i + vec3(1,1,1)), f.x), f.y), f.z); }
float g(vec3 p){ return ns(p * 9.) * .55 + ns(p * 21.) * .3 + ns(p * 47.) * .15; }
void main(){
 float e = .012, b = g(lp);
 vec3 bump = vec3(g(lp + vec3(e,0,0)) - b, g(lp + vec3(0,e,0)) - b, g(lp + vec3(0,0,e)) - b) / e;
 vec3 n = normalize(normalize(vn) - bump * .075);
 float key = max(dot(n, normalize(vec3(-.66, .68, .22))), 0.);
 float rim = pow(1. - max(n.z, 0.), 2.4) * smoothstep(-.35, .7, dot(n, normalize(vec3(.8, -.25, .1))));
 vec3 rock = mix(vec3(.30, .26, .30), vec3(.62, .54, .52), b);
 vec3 c = rock * (vec3(1.45, 1.22, 1.08) * key + vec3(.035, .02, .07)) + vec3(.55, .25, 1.) * rim * 1.15;
 gl_FragColor = vec4(pow(c, vec3(.85)) * dim, 1.); }`;

if (gl) {
  const program = gl.createProgram();
  for (const [type, source] of [[gl.VERTEX_SHADER, VERT], [gl.FRAGMENT_SHADER, FRAG]]) { const s = gl.createShader(type); gl.shaderSource(s, source); gl.compileShader(s); gl.attachShader(program, s); }
  gl.linkProgram(program); gl.useProgram(program); gl.enable(gl.DEPTH_TEST);
  const at = {}; for (const u of ['rot', 'place', 'aspect', 'dim']) at[u] = gl.getUniformLocation(program, u);
  const aP = gl.getAttribLocation(program, 'p'), aN = gl.getAttribLocation(program, 'n');
  gl.enableVertexAttribArray(aP); gl.enableVertexAttribArray(aN);
  const shapes = [makeRock(3), makeRock(11), makeRock(27)];

  /* where each rock floats: the section it belongs to, x and y inside it (0 to 1), size in px,
     depth (how much slower or faster than the page it moves), shape. The second list is for phones. */
  const wide = [['hero', .86, .5, 215, .25, 0], ['hero', .6, .88, 46, -.12, 1], ['hero', .97, .93, 78, -.3, 2], ['hero', .52, .1, 20, .5, 2],
    ['worlds', .86, .42, 105, -.2, 1], ['worlds', .74, .8, 30, .2, 2], ['pair', .94, .1, 60, -.15, 0], ['witness', .93, .12, 84, -.2, 2], ['us', .85, .62, 170, .2, 1], ['us', .66, .9, 34, -.25, 0]];
  const phone = [['hero', .74, .83, 128, .2, 0], ['hero', .2, .84, 24, -.1, 1], ['hero', .4, .95, 14, .3, 2], ['us', .8, .86, 88, .1, 1], ['us', .3, .9, 18, -.1, 0]];

  let time = 0, last = 0, running = !calm.matches;
  const draw = () => {
    const w = innerWidth, h = innerHeight, dpr = Math.min(devicePixelRatio || 1, 2);
    if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) { canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr); gl.viewport(0, 0, canvas.width, canvas.height); }
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniform1f(at.aspect, w / h);
    (w < 900 ? phone : wide).forEach(([id, x, y, size, depth, shape], i) => {
      const box = document.getElementById(id).getBoundingClientRect();
      const drift = id === 'hero' ? box.top : box.top + box.height / 2 - h / 2;
      const r = size * (w < 900 ? 1 : Math.min(1.25, Math.max(.75, w / 1280)));
      const px = box.left + box.width * x + Math.sin(time * .23 + i * 2) * 7;
      const py = box.top + box.height * y - (calm.matches ? 0 : drift * depth) + Math.sin(time * .5 + i * 1.7) * 10;
      if (py < -r * 1.5 || py > h + r * 1.5) return;
      const a = time * (.1 + .03 * (i % 3)) + i * 2.1, b = .4 + i + time * .03, ca = Math.cos(a), sa = Math.sin(a), cb = Math.cos(b), sb = Math.sin(b);
      gl.clear(gl.DEPTH_BUFFER_BIT);
      gl.uniformMatrix3fv(at.rot, false, [ca, sa * sb, -sa * cb, 0, cb, sb, sa, -ca * sb, ca * cb]);
      gl.uniform4f(at.place, px / w * 2 - 1, 1 - py / h * 2, r / h * 2, 0);
      gl.uniform1f(at.dim, size < 40 ? .7 : 1);
      const s = shapes[shape];
      gl.bindBuffer(gl.ARRAY_BUFFER, s.pos); gl.vertexAttribPointer(aP, 3, gl.FLOAT, false, 0, 0);
      gl.bindBuffer(gl.ARRAY_BUFFER, s.nor); gl.vertexAttribPointer(aN, 3, gl.FLOAT, false, 0, 0);
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, s.idx); gl.drawElements(gl.TRIANGLES, s.n, gl.UNSIGNED_SHORT, 0);
    });
  };
  const loop = now => {
    if (!running) return;
    time += Math.min(now - last, 50) / 1000; last = now; draw(); requestAnimationFrame(loop);
  };
  const set = on => { running = on; button.textContent = on ? 'Pause the rocks' : 'Move the rocks'; if (on) { last = performance.now(); requestAnimationFrame(loop); } else draw(); };
  button.hidden = false; button.onclick = () => set(!running);
  addEventListener('scroll', () => { if (!running) draw(); }, {passive: true});
  addEventListener('resize', () => { if (!running) draw(); });
  set(running);
}
}
