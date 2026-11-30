const WIDTH = 768;
const HEIGHT = 576;
const DURATION = 4000;
const FRAME_STEP = 250;
const MAX_PNG_BYTES = 16 * 1024 * 1024;

const preview = document.querySelector("#preview");
const playButton = document.querySelector("#play");
const timeControl = document.querySelector("#time");
const timeLabel = document.querySelector("#time-label");
const openImage = document.querySelector("#open-image");
const retrieveButton = document.querySelector("#retrieve");
const imageFile = document.querySelector("#image-file");
const exportButton = document.querySelector("#export-frame");
const status = document.querySelector("#status");
const app = new PIXI.Application();

let sprite;
let ownedTexture;
let position = 0;
let playing = false;

function paint(milliseconds, draw = true) {
  position = milliseconds;
  const fraction = position / DURATION;
  sprite.x = WIDTH / 2 - 128 * Math.cos(2 * Math.PI * fraction);
  sprite.y = HEIGHT / 2;
  timeControl.value = String(Math.round(position / FRAME_STEP) * FRAME_STEP);
  timeLabel.value = (position / 1000).toFixed(2) + " s";
  if (draw) app.render();
}

function setPlayback(value) {
  playing = value;
  playButton.textContent = value ? "Pause" : "Play";
  playButton.setAttribute("aria-pressed", String(value));
  if (value) app.start();
  else app.stop();
}

function setTexture(texture, ownsTexture = false) {
  const previous = ownedTexture;
  sprite.texture = texture;
  sprite.scale.set(Math.min(384 / texture.width, 384 / texture.height));
  ownedTexture = ownsTexture ? texture : undefined;
  paint(0);
  previous?.destroy(true);
  playButton.disabled = false;
  timeControl.disabled = false;
  exportButton.disabled = false;
}

async function start() {
  await app.init({width: WIDTH, height: HEIGHT, resolution: 1, autoStart: false,
    preference: ["webgl", "canvas"], backgroundAlpha: 1});
  preview.dataset.renderer = PIXI.RendererType?.[app.renderer.type] ?? app.renderer.name ?? "PixiJS";
  preview.append(app.canvas);
  const ground = new PIXI.Graphics().rect(0, 0, WIDTH, HEIGHT).fill(0xe9eef2);
  sprite = new PIXI.Sprite();
  sprite.anchor.set(.5);
  app.stage.addChild(ground, sprite);
  app.ticker.add(ticker => paint((position + ticker.deltaMS) % DURATION, false));
  openImage.disabled = false;
  retrieveButton.disabled = false;
  status.textContent = "Retrieve the approved image or open a saved PNG.";
}

playButton.addEventListener("click", () => {
  if (!playing && position === DURATION) paint(0);
  setPlayback(!playing);
});
timeControl.addEventListener("input", () => {
  setPlayback(false);
  paint(Number(timeControl.value));
});
retrieveButton.addEventListener("click", async () => {
  retrieveButton.disabled = true;
  openImage.disabled = true;
  status.textContent = "Retrieving the approved image…";
  try {
    const response = await fetch("/retrieve", {method: "POST"});
    if (!response.ok) throw new Error();
    setTexture(await PIXI.Assets.load("/source.png"));
    status.textContent = "Approved Magic Hour image loaded.";
  } catch {
    status.textContent = "Couldn’t retrieve the approved image.";
  } finally {
    openImage.disabled = false;
  }
});
openImage.addEventListener("click", () => imageFile.click());
imageFile.addEventListener("change", async () => {
  const file = imageFile.files[0];
  if (!file) return;
  if (file.type !== "image/png" || file.size === 0 || file.size > MAX_PNG_BYTES) {
    status.textContent = "Choose a PNG image smaller than 16 MB.";
    imageFile.value = "";
    return;
  }
  openImage.disabled = true;
  setPlayback(false);
  const imageUrl = URL.createObjectURL(file);
  try {
    const image = new Image();
    image.src = imageUrl;
    await image.decode();
    setTexture(PIXI.Texture.from(image), true);
    status.textContent = "Image opened.";
  } catch {
    status.textContent = "Couldn’t open that PNG.";
  } finally {
    URL.revokeObjectURL(imageUrl);
    imageFile.value = "";
    openImage.disabled = false;
  }
});
exportButton.addEventListener("click", async () => {
  setPlayback(false);
  exportButton.disabled = true;
  try {
    const millis = Math.round(position);
    const canvas = app.renderer.extract.canvas({
      target: app.stage, frame: new PIXI.Rectangle(0, 0, WIDTH, HEIGHT), resolution: 1,
    });
    const blob = await new Promise(resolve => canvas.toBlob(resolve, "image/png"));
    if (!blob) throw new Error("PNG export failed");
    const href = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = href;
    link.download = "magic-hour-pixi-" + millis + "ms.png";
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(href), 3000);
    status.textContent = "PNG exported.";
  } catch {
    status.textContent = "Couldn’t export this frame.";
  } finally {
    exportButton.disabled = false;
  }
});
start().catch(error => {
  console.error(error);
  status.textContent = "This browser couldn’t start the PixiJS renderer.";
});
