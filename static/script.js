const root = document.documentElement;
const terminal = document.getElementById("terminal");
const command = document.getElementById("command");
const output = document.getElementById("output");
const continueButton = document.getElementById("continue");
const site = document.getElementById("site");
const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
const wait = (ms) => new Promise((done) => setTimeout(done, calm ? 0 : ms));

/* ---------- Silicon wafer ---------- */
const canvas = document.getElementById("wafer");
const ctx = canvas.getContext("2d");
let dies = [], size = 0, cx = 0, cy = 0, radius = 0;
let power = root.classList.contains("booting") ? 0 : 1; // 0 = off, 1 = fully lit
let powerOn = power === 1;
let pointer = { x: -9999, y: -9999 };
let visible = true, last = 0;

function layout() {
  const w = canvas.clientWidth, h = canvas.clientHeight;
  const scale = Math.min(devicePixelRatio || 1, 2);
  canvas.width = w * scale;
  canvas.height = h * scale;
  ctx.setTransform(scale, 0, 0, scale, 0, 0);
  const phone = w <= 760;
  radius = phone ? w * 0.52 : Math.min(h * 0.54, w * 0.31);
  cx = phone ? w * 0.72 : w * 0.81;
  cy = phone ? h * 0.27 : h * 0.52;
  size = (radius * 2) / 25;
  dies = [];
  for (let row = -12; row <= 12; row++) {
    for (let col = -12; col <= 12; col++) {
      const reach = Math.hypot(Math.abs(col) + 0.5, Math.abs(row) + 0.5) / 12.5;
      if (reach < 0.97) dies.push({ x: cx + col * size, y: cy + row * size, reach, heat: 0, seed: Math.random() });
    }
  }
}

function draw(time) {
  ctx.clearRect(0, 0, canvas.clientWidth, canvas.clientHeight);
  ctx.beginPath();
  ctx.arc(cx, cy, radius, 0, Math.PI * 2);
  ctx.fillStyle = "#201047";
  ctx.fill();
  ctx.strokeStyle = "#7c3cf0";
  ctx.lineWidth = 1.5;
  ctx.stroke();
  const s = size * 0.84;
  for (const die of dies) {
    const near = Math.max(0, 1 - Math.hypot(die.x - pointer.x, die.y - pointer.y) / (size * 3.2));
    die.heat = Math.max(near, die.heat * 0.94);
    const lit = Math.min(1, Math.max(0, (power * 1.3 - die.reach) * 5));
    // A slow band of light moves diagonally across the disc.
    const band = 0.5 + 0.5 * Math.sin((die.x - cx) / radius * 2.6 + (die.y - cy) / radius * 1.7 - time * 0.0005);
    const glow = lit * (0.12 + band * band * 0.75 + die.seed * 0.13);
    const edge = lit > 0 && lit < 1 ? 1 : die.heat;
    const hue = 256 + band * 34 * lit + edge * 14;
    const light = 17 + glow * 41 + edge * 28;
    ctx.fillStyle = `hsl(${hue} ${62 + glow * 26}% ${Math.min(light, 84)}%)`;
    ctx.fillRect(die.x - s / 2, die.y - s / 2, s, s);
    ctx.fillStyle = `hsl(${hue} 70% ${Math.min(light, 84) * 0.72}%)`;
    ctx.fillRect(die.x - s * 0.3, die.y - s * 0.3, s * 0.34, s * 0.6);
    ctx.fillRect(die.x + s * 0.14, die.y - s * 0.3, s * 0.18, s * 0.26);
  }
}

function frame(time) {
  const step = Math.min(50, time - last);
  last = time;
  if (powerOn && power < 1) power = Math.min(1, power + step / 1100);
  if (visible) draw(time);
  requestAnimationFrame(frame);
}

layout();
addEventListener("resize", () => { layout(); if (calm) draw(1800); });
if (calm) {
  draw(1800);
} else {
  requestAnimationFrame(frame);
  addEventListener("pointermove", (e) => {
    const box = canvas.getBoundingClientRect();
    pointer = { x: e.clientX - box.left, y: e.clientY - box.top };
  });
  document.addEventListener("pointerleave", () => { pointer = { x: -9999, y: -9999 }; });
  new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; }).observe(canvas);
}

/* ---------- Launch terminal ---------- */
let running = false;

async function openTerminal() {
  site.inert = true;
  running = false;
  output.textContent = "";
  terminal.classList.remove("running", "leaving");
  continueButton.focus({ preventScroll: true });
  const text = command.dataset.text;
  if (calm) return;
  for (let i = 0; i <= text.length && !running; i++) {
    command.textContent = text.slice(0, i);
    await wait(55);
  }
  command.textContent = text;
}

async function launch() {
  if (running) return;
  running = true;
  command.textContent = command.dataset.text;
  terminal.classList.add("running");
  for (const line of JSON.parse(output.dataset.lines)) {
    const p = document.createElement("p");
    p.textContent = line;
    output.append(p);
    await wait(320);
  }
  powerOn = true;
  if (calm) { power = 1; draw(1800); }
  terminal.classList.add("leaving");
  await wait(480);
  root.classList.remove("booting");
  site.inert = false;
  try { sessionStorage.setItem("launched", "yes"); } catch (e) {}
  document.querySelector("h1").focus({ preventScroll: true });
}

continueButton.addEventListener("click", launch);
addEventListener("keydown", (e) => {
  if (e.key === "Enter" && root.classList.contains("booting")) { e.preventDefault(); launch(); }
});
document.getElementById("replay").addEventListener("click", () => {
  scrollTo({ top: 0, behavior: "instant" });
  power = 0;
  powerOn = false;
  if (calm) draw(1800);
  root.classList.add("booting");
  openTerminal();
});
if (root.classList.contains("booting")) openTerminal();
