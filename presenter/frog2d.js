// "Inspector Croak" in 2D: the Scout Files frog detective drawn as flat SVG, in the same style as Scout the gorilla
// (presenter.js). Pure function of state: draw({t, emo, mouth, slam, fistY}) sets every attribute, and emo is the
// blended face parameters from presenter.js EMOTIONS, so the same mood cues drive both presenters.
const NS = "http://www.w3.org/2000/svg";
const lerp = (a, b, k) => a + (b - a) * k;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const mix = (c1, c2, k) => `rgb(${c1.map((v, i) => Math.round(lerp(v, c2[i], k))).join(",")})`;
const hash = (n) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };

function el(tag, attrs = {}, parent) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  if (parent) parent.appendChild(e);
  return e;
}

const SKIN = [86, 168, 60], SKIN_DARK = [58, 130, 42], RAGE = [196, 78, 52];
const BELLY = [232, 239, 176], BELLY_RAGE = [246, 196, 170];
const COAT = ["#b89062", "#8a6a42"], COAT_DARK = "#7a5a36", HAT = "#6a4a30", HAT_DARK = "#4a3220", INK = "#1d1712";

export function createFrog2D(container, opts = {}) {
  const T = { accent: "#e5484d", ...(opts.theme || {}) };
  const W = 700, H = 760;
  const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, width: "100%", height: "100%", style: "overflow:visible" });
  container.appendChild(svg);
  const defs = el("defs", {}, svg);
  const coatGrad = el("linearGradient", { id: "f2coat", x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
  el("stop", { offset: 0, "stop-color": COAT[0] }, coatGrad);
  el("stop", { offset: 1, "stop-color": COAT[1] }, coatGrad);
  const deskGrad = el("linearGradient", { id: "f2desk", x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
  el("stop", { offset: 0, "stop-color": "#4b301f" }, deskGrad);
  el("stop", { offset: 1, "stop-color": "#24160d" }, deskGrad);
  const glow = el("radialGradient", { id: "f2rage", cx: 0.5, cy: 0.5, r: 0.5 }, defs);
  el("stop", { offset: 0, "stop-color": "#ff3b2f", "stop-opacity": 0.55 }, glow);
  el("stop", { offset: 1, "stop-color": "#ff3b2f", "stop-opacity": 0 }, glow);
  const lamp = el("radialGradient", { id: "f2lamp", cx: 0.5, cy: 0.5, r: 0.5 }, defs);
  el("stop", { offset: 0, "stop-color": "#ffcf8a", "stop-opacity": 0.32 }, lamp);
  el("stop", { offset: 1, "stop-color": "#ffcf8a", "stop-opacity": 0 }, lamp);

  el("ellipse", { cx: 350, cy: 300, rx: 320, ry: 300, fill: "url(#f2lamp)" }, svg);           // warm desk-lamp glow
  const rageGlow = el("ellipse", { cx: 350, cy: 300, rx: 330, ry: 300, fill: "url(#f2rage)", opacity: 0 }, svg);

  const fig = el("g", {}, svg);
  const OUT = { stroke: INK, "stroke-width": 6, "stroke-linejoin": "round" };

  // ---- trench coat ----
  const torso = el("g", {}, fig);
  el("path", { d: "M40 760 C40 575 150 486 350 486 C550 486 660 575 660 760 Z", fill: "url(#f2coat)", ...OUT }, torso);
  el("path", { d: "M296 492 L350 620 L404 492 Z", fill: "#f1ece2" }, torso);                      // shirt
  el("path", { d: "M338 512 L362 512 L374 650 L350 680 L326 650 Z", fill: T.accent, ...OUT, "stroke-width": 4 }, torso); // tie
  el("path", { d: "M296 492 L350 620 L240 574 Z M404 492 L350 620 L460 574 Z", fill: COAT_DARK, ...OUT, "stroke-width": 4 }, torso); // lapels
  el("path", { d: "M230 500 L272 452 L306 498 Z M470 500 L428 452 L394 498 Z", fill: COAT[0], ...OUT, "stroke-width": 4 }, torso);    // popped collar
  for (const y of [640, 700]) for (const x of [262, 438]) el("circle", { cx: x, cy: y, r: 9, fill: "#3a2614" }, torso);   // buttons

  // ---- throat sac (puffs when angry / laughing), behind the head ----
  const sac = el("ellipse", { cx: 350, cy: 476, rx: 70, ry: 30, ...OUT, "stroke-width": 5 }, fig);

  // ---- head ----
  const head = el("g", {}, fig);
  // fedora behind the eye bulges
  const hat = el("g", { transform: "rotate(-5 350 130)" }, head);
  el("path", { d: "M278 140 C276 92 296 58 350 56 C404 58 424 92 422 140 Z", fill: HAT, ...OUT }, hat);
  el("path", { d: "M300 78 C330 92 370 92 400 78", fill: "none", stroke: HAT_DARK, "stroke-width": 6, "stroke-linecap": "round" }, hat);
  el("rect", { x: 280, y: 116, width: 140, height: 20, fill: T.accent, ...OUT, "stroke-width": 4 }, hat);
  el("ellipse", { cx: 350, cy: 142, rx: 132, ry: 22, fill: HAT, ...OUT }, hat);
  // eye bulges
  const bulgeL = el("circle", { cx: 252, cy: 182, r: 72, ...OUT }, head);
  const bulgeR = el("circle", { cx: 448, cy: 182, r: 72, ...OUT }, head);
  // head dome
  const dome = el("path", { d: "M128 340 C128 214 236 172 350 172 C464 172 572 214 572 340 C572 446 476 494 350 494 C224 494 128 446 128 340 Z", ...OUT }, head);
  // cover the bulge outlines where they meet the dome
  const seamL = el("ellipse", { cx: 262, cy: 222, rx: 66, ry: 34 }, head);
  const seamR = el("ellipse", { cx: 438, cy: 222, rx: 66, ry: 34 }, head);
  // pale lower face / chin
  const belly = el("path", { d: "M176 372 C206 458 288 492 350 492 C412 492 494 458 524 372 C450 410 250 410 176 372 Z" }, head);
  // spots
  const spots = [[200, 300, 14], [500, 296, 11], [470, 250, 8], [230, 256, 9]].map(([x, y, r]) => el("circle", { cx: x, cy: y, r, opacity: 0.55 }, head));
  // nostrils
  el("ellipse", { cx: 330, cy: 302, rx: 7, ry: 5, fill: INK }, head);
  el("ellipse", { cx: 370, cy: 302, rx: 7, ry: 5, fill: INK }, head);
  const blushL = el("ellipse", { cx: 214, cy: 360, rx: 30, ry: 14, fill: "#ff8a9a" }, head);
  const blushR = el("ellipse", { cx: 486, cy: 360, rx: 30, ry: 14, fill: "#ff8a9a" }, head);

  // eyes inside the bulges: white, golden iris, horizontal frog pupil, skin lid that closes and slants
  function makeEye(cx, side) {
    const cy = 186;
    const g = el("g", {}, head);
    const clipId = "f2eye" + cx;
    const cp = el("clipPath", { id: clipId }, defs);
    const clipE = el("ellipse", { cx, cy, rx: 50, ry: 52 }, cp);
    const white = el("ellipse", { cx, cy, rx: 50, ry: 52, fill: "#fbf9f0" }, g);
    const inner = el("g", { "clip-path": `url(#${clipId})` }, g);
    const iris = el("circle", { cx, cy: cy + 4, r: 30, fill: "#e0a326" }, inner);
    const pupil = el("ellipse", { cx, cy: cy + 4, rx: 18, ry: 11, fill: "#0d0a08" }, inner);
    const shine = el("circle", { cx: cx + 9, cy: cy - 6, r: 7, fill: "#fff" }, inner);
    const lid = el("rect", { x: cx - 70, y: cy - 130, width: 140, height: 80 }, inner);
    const low = el("rect", { x: cx - 70, y: cy + 60, width: 140, height: 80 }, inner);
    const lidLine = el("path", { fill: "none", stroke: INK, "stroke-width": 6, "stroke-linecap": "round" }, g);
    const ring = el("ellipse", { cx, cy, rx: 50, ry: 52, fill: "none", stroke: INK, "stroke-width": 5 }, g);
    return { cx, cy, side, clipE, white, iris, pupil, shine, lid, low, lidLine, ring };
  }
  const eyeL = makeEye(252, 1), eyeR = makeEye(448, -1);

  // mouth: a wide frog grin across the face
  const mouthClip = el("clipPath", { id: "f2mouthclip" }, defs);
  const mouthClipPath = el("path", {}, mouthClip);
  const mouthG = el("g", {}, head);
  const mouthFill = el("path", { fill: "#5a1624" }, mouthG);
  const mouthInner = el("g", { "clip-path": "url(#f2mouthclip)" }, mouthG);
  const tongue = el("ellipse", { cx: 350, cy: 0, rx: 60, ry: 22, fill: "#e0607a" }, mouthInner);
  const mouthLine = el("path", { fill: "none", stroke: INK, "stroke-width": 7, "stroke-linecap": "round", "stroke-linejoin": "round" }, mouthG);

  // anger + sweat + tears + steam
  const vein = el("g", { transform: "translate(500 120)" }, head);
  for (const r of [0, 90, 180, 270])
    el("path", { d: "M6 -4 C14 -14 22 -8 18 0", fill: "none", stroke: "#ff3b3b", "stroke-width": 8, "stroke-linecap": "round", transform: `rotate(${r})` }, vein);
  const sweat = el("path", { d: "M540 236 C528 258 530 272 540 274 C550 272 552 258 540 236 Z", fill: "#7fd3ff" }, head);
  const tears = [252, 448].map((x) => el("path", { d: `M${x + (x < 350 ? -52 : 52)} 214 C${x + (x < 350 ? -64 : 64)} 240 ${x + (x < 350 ? -60 : 60)} 254 ${x + (x < 350 ? -52 : 52)} 254 C${x + (x < 350 ? -44 : 44)} 254 ${x + (x < 350 ? -40 : 40)} 240 ${x + (x < 350 ? -52 : 52)} 214 Z`, fill: "#7fd3ff" }, head));
  const steamG = el("g", {}, fig);
  const puffs = [];
  for (let i = 0; i < 8; i++) puffs.push(el("circle", { r: 20, fill: "#f4f1ff" }, steamG));

  // ---- desk + three-fingered frog hands ----
  const deskG = el("g", {}, svg);
  const hands = [el("g", {}, deskG), el("g", {}, deskG)];
  const handSkins = [];
  for (const h of hands) {
    el("rect", { x: -60, y: -40, width: 120, height: 78, rx: 30, fill: COAT[1], stroke: INK, "stroke-width": 5 }, h);   // sleeve
    el("rect", { x: -64, y: -46, width: 128, height: 18, rx: 8, fill: COAT_DARK, stroke: INK, "stroke-width": 4 }, h);  // cuff
    const palm = el("ellipse", { cx: 0, cy: -62, rx: 48, ry: 30, stroke: INK, "stroke-width": 5 }, h);
    handSkins.push(palm);
    for (const dx of [-34, 0, 34]) {
      const f = el("path", { d: `M${dx - 9} -70 L${dx - 9} -100 Q${dx} -112 ${dx + 9} -100 L${dx + 9} -70 Z`, stroke: INK, "stroke-width": 4 }, h);
      const pad = el("circle", { cx: dx, cy: -104, r: 13, stroke: INK, "stroke-width": 4 }, h);
      handSkins.push(f, pad);
    }
  }
  el("rect", { x: -220, y: 600, width: W + 440, height: 26, rx: 6, fill: T.accent }, deskG);
  const deskFront = el("rect", { x: -220, y: 624, width: W + 440, height: 140, fill: "url(#f2desk)" }, deskG);

  const skinNodes = () => [bulgeL, bulgeR, dome, seamL, seamR, eyeL.lid, eyeR.lid, eyeL.low, eyeR.low, ...handSkins];

  function eyeDraw(e, s, blink, gx, gy) {
    const open = Math.max(0.04, s.eye * blink);
    const ry = 52 * Math.min(open, 1.3), rx = 50 * (1 + (s.eye - 1) * 0.2);
    for (const n of [e.clipE, e.white, e.ring]) { n.setAttribute("ry", ry); n.setAttribute("rx", rx); }
    const px = e.cx + gx, py = e.cy + 4 + gy;
    e.iris.setAttribute("cx", px); e.iris.setAttribute("cy", py);
    e.iris.setAttribute("r", 30 * (0.85 + 0.15 * s.pupil));
    e.pupil.setAttribute("cx", px); e.pupil.setAttribute("cy", py);
    e.pupil.setAttribute("rx", 18 * s.pupil); e.pupil.setAttribute("ry", 11 * s.pupil);
    e.shine.setAttribute("cx", px + 9); e.shine.setAttribute("cy", py - 10);
    // upper lid slants toward the middle when angry, droops when smug/sad
    const slant = s.brow * 0.9 * e.side + (s.asym || 0) * (e.side < 0 ? -8 : 0);
    const lidY = e.cy - ry + Math.max(0, s.brow) * 0.8 + (s.eye < 0.8 ? (0.8 - s.eye) * 40 : 0);
    e.lid.setAttribute("y", lidY - 80);
    e.lid.setAttribute("transform", `rotate(${slant} ${e.cx} ${lidY})`);
    const lowY = e.cy + ry - (s.laugh || 0) * 30 - Math.max(0, s.smile - 0.5) * 16;
    e.low.setAttribute("y", lowY);
    const a = (slant * Math.PI) / 180;
    const y1 = lidY - Math.tan(a) * rx, y2 = lidY + Math.tan(a) * rx;
    e.lidLine.setAttribute("d", blink < 0.25 ? `M${e.cx - rx} ${e.cy} Q${e.cx} ${e.cy + 8} ${e.cx + rx} ${e.cy}` : `M${e.cx - rx} ${y1} L${e.cx + rx} ${y2}`);
    e.lidLine.setAttribute("opacity", blink < 0.25 || s.brow > 8 || s.eye < 0.8 ? 1 : 0);
    if ((s.laugh || 0) > 0.5) {
      for (const n of [e.white, e.iris, e.pupil, e.shine, e.ring]) n.setAttribute("opacity", 0);
      e.lidLine.setAttribute("d", `M${e.cx - 40} ${e.cy + 12} Q${e.cx} ${e.cy - 30} ${e.cx + 40} ${e.cy + 12}`);
      e.lidLine.setAttribute("opacity", 1);
    } else for (const n of [e.white, e.iris, e.pupil, e.shine, e.ring]) n.setAttribute("opacity", 1);
  }

  function mouthDraw(s, open) {
    const cx = 350, cy = 376;
    const round = s.round;
    const W2 = lerp(150 * s.width, 60, round) + open * 6;
    const smile = s.smile;
    const cornerY = cy - smile * 22;
    const o = Math.max(open, round * 0.85);
    const upY = cy - 2 - o * 8;
    const loY = cy + 6 + o * 70 + Math.max(0, smile) * 18;
    const bulge = round * 30;
    const d = `M${cx - W2} ${cornerY} C${cx - W2 * 0.55} ${upY + smile * 10 - bulge * 0.5} ${cx + W2 * 0.55} ${upY + smile * 10 - bulge * 0.5} ${cx + W2} ${cornerY} C${cx + W2 * 0.65 + bulge * 0.3} ${loY} ${cx - W2 * 0.65 - bulge * 0.3} ${loY} ${cx - W2} ${cornerY} Z`;
    const visible = o > 0.05;
    mouthClipPath.setAttribute("d", d);
    mouthFill.setAttribute("d", d);
    mouthFill.setAttribute("opacity", visible ? 1 : 0);
    tongue.setAttribute("cy", loY - 10);
    tongue.setAttribute("opacity", o > 0.25 ? 1 : 0);
    mouthLine.setAttribute("d", visible ? d : `M${cx - W2} ${cornerY} Q${cx} ${cy + smile * 30} ${cx + W2} ${cornerY}`);
  }

  function draw({ t, emo, mouth = 0, slam = 0, fistY = 0 }) {
    const s = emo;
    const breathe = Math.sin(t * 2 * Math.PI * 0.28) * 4;
    const bob = mouth * 3 + (s.laugh || 0) * Math.sin(t * Math.PI * 8.4) * 7 + s.bounce * Math.abs(Math.sin(t * Math.PI * 3.2)) * -12;
    const shakeX = s.shake * (Math.sin(t * 71) * 0.6 + Math.sin(t * 113) * 0.4);
    const shakeY = s.shake * 0.4 * Math.sin(t * 97);
    fig.setAttribute("transform", `translate(${shakeX} ${breathe * 0.5 + bob + shakeY + slam * 10})`);
    const tilt = s.tilt + Math.sin(t * 0.9) * 1.5 + mouth * Math.sin(t * 5) * 1.2;
    head.setAttribute("transform", `rotate(${tilt} 350 480)`);
    hat.setAttribute("transform", `rotate(${-6 + Math.sin(t * 1.1) * 1.2 - (s.round || 0) * 8} 350 130) translate(350 ${88 - (s.round || 0) * 18 - (s.red > 0.6 ? Math.abs(Math.sin(t * 20)) * 6 : 0)}) scale(1.35) translate(-350 -130)`);   // big fedora sitting above the eyes; pops up when shocked, rattles when furious   // hat pops up when shocked, rattles when furious

    const period = 3.6, k = Math.floor(t / period), ph = t - k * period - hash(k) * 2.2;
    const blink = ph > 0 && ph < 0.14 ? Math.abs(ph - 0.07) / 0.07 : 1;
    const g = Math.sin(t * 0.7) > 0.85 ? 1 : 0;
    const gx = Math.sin(t * 0.37) * 5, gy = -g * 10;

    const skin = mix(SKIN, RAGE, s.red * 0.8);
    for (const n of skinNodes()) n.setAttribute("fill", skin);
    for (const n of spots) n.setAttribute("fill", mix(SKIN_DARK, RAGE, s.red * 0.5));
    belly.setAttribute("fill", mix(BELLY, BELLY_RAGE, s.red));
    rageGlow.setAttribute("opacity", Math.max(0, s.red - 0.3) * (0.8 + 0.2 * Math.sin(t * 12)));
    blushL.setAttribute("opacity", s.blush * 0.5); blushR.setAttribute("opacity", s.blush * 0.5);

    // throat sac puffs with anger or laughter
    const puff = Math.max(s.red * 0.9, (s.laugh || 0) * 0.7) * (0.8 + 0.2 * Math.sin(t * 6));
    sac.setAttribute("rx", 70 + puff * 60); sac.setAttribute("ry", 30 + puff * 50);
    sac.setAttribute("cy", 476 + puff * 20);
    sac.setAttribute("fill", mix(BELLY, BELLY_RAGE, s.red));
    sac.setAttribute("opacity", puff > 0.05 ? 1 : 0);

    eyeDraw(eyeL, s, blink, gx, gy);
    eyeDraw(eyeR, s, blink, gx, gy);
    const laughBeat = (s.laugh || 0) * Math.abs(Math.sin(t * Math.PI * 4.2));
    mouthDraw(s, Math.max(mouth, laughBeat * 0.75));
    tears.forEach((tr, i) => {
      const drop = ((t * 0.9 + i * 0.45) % 1);
      tr.setAttribute("opacity", (s.laugh || 0) > 0.5 ? (1 - drop) : 0);
      tr.setAttribute("transform", `translate(0 ${drop * 40})`);
    });
    vein.setAttribute("opacity", s.vein > 0.5 ? (s.vein - 0.5) * 2 : 0);
    vein.setAttribute("transform", `translate(500 120) scale(${1 + 0.12 * Math.sin(t * 14)})`);
    sweat.setAttribute("opacity", s.round * 0.9 + (s.smile < -0.4 && s.red < 0.2 ? 0.6 : 0));
    puffs.forEach((p, i) => {
      const side = i % 2 ? 1 : -1, life = ((t * 1.3 + i * 0.37) % 1);
      p.setAttribute("cx", 350 + side * (150 + life * 90 + hash(i) * 20));
      p.setAttribute("cy", 160 - life * 170);
      p.setAttribute("r", 14 + life * 32);
      p.setAttribute("opacity", s.steam * (1 - life) * 0.85);
    });

    const up = s.red > 0.5 ? Math.max(0, Math.sin(t * 6)) * 6 : 0;
    hands[0].setAttribute("transform", `translate(${196 + shakeX * 0.3} ${618 - up + fistY})`);
    hands[1].setAttribute("transform", `translate(${504 + shakeX * 0.3} ${618 - up + fistY})`);
    deskG.setAttribute("transform", `translate(0 ${slam * 6})`);
  }

  return { draw, svg, deskFront };
}
