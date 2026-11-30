const SIZE = 768;
const BACKGROUND = "#e9eee8";
const MAX_PNG_BYTES = 16 * 1024 * 1024;
const MAX_PROJECT_BYTES = 23 * 1024 * 1024;
const PNG_DATA_PREFIX = "data:image/png;base64,";

const stage = new Konva.Stage({container: "canvas", width: SIZE, height: SIZE});
const layer = new Konva.Layer();
const backdrop = new Konva.Rect({
  width: SIZE, height: SIZE, fill: BACKGROUND, listening: false,
});
const photo = new Konva.Image({draggable: true});
layer.add(backdrop, photo);
stage.add(layer);

const status = document.querySelector("#status");
const saveButton = document.querySelector("#save-project");
const exportButton = document.querySelector("#export-png");
const imageInput = document.querySelector("#image-file");
const projectInput = document.querySelector("#project-file");
let imageData = null;

function clamp(position) {
  return {
    x: Math.round(Math.max(0, Math.min(SIZE - photo.width(), position.x))),
    y: Math.round(Math.max(0, Math.min(SIZE - photo.height(), position.y))),
  };
}
photo.dragBoundFunc(clamp);
photo.on("mouseenter", () => { stage.container().style.cursor = "grab"; });
photo.on("mouseleave", () => { stage.container().style.cursor = "default"; });
photo.on("dragstart", () => { stage.container().style.cursor = "grabbing"; });
photo.on("dragend", () => {
  stage.container().style.cursor = "grab";
  status.textContent = "Image moved.";
});

function readPng(blob) {
  if (blob.type !== "image/png" || blob.size < 8 || blob.size > MAX_PNG_BYTES) {
    return Promise.reject(new Error("Choose a PNG image smaller than 16 MB."));
  }
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(String(reader.result));
    reader.onerror = () => reject(new Error("Couldn’t read that PNG."));
    reader.readAsDataURL(blob);
  });
}

async function placeImage(source, position) {
  const image = new Image();
  image.src = source;
  try {
    await image.decode();
  } catch {
    throw new Error("Couldn’t open the PNG in this project.");
  }
  const scale = Math.min(640 / image.naturalWidth, 640 / image.naturalHeight, 1);
  const width = Math.max(1, Math.round(image.naturalWidth * scale));
  const height = Math.max(1, Math.round(image.naturalHeight * scale));
  photo.setAttrs({image, width, height});
  photo.position(clamp(position ?? {x: (SIZE - width) / 2, y: (SIZE - height) / 2}));
  imageData = source;
  layer.draw();
  saveButton.disabled = false;
  exportButton.disabled = false;
}

function download(href, name) {
  const link = document.createElement("a");
  link.href = href;
  link.download = name;
  document.body.append(link);
  link.click();
  link.remove();
}

saveButton.addEventListener("click", () => {
  const scene = {format: 1, image: imageData, x: photo.x(), y: photo.y()};
  const file = new Blob([JSON.stringify(scene)], {type: "application/json"});
  const href = URL.createObjectURL(file);
  download(href, "magic-hour-canvas.json");
  setTimeout(() => URL.revokeObjectURL(href), 3000);
  status.textContent = "Project saved.";
});
exportButton.addEventListener("click", () => {
  try {
    download(stage.toDataURL({pixelRatio: 1}), "magic-hour-canvas.png");
    status.textContent = "PNG exported.";
  } catch {
    status.textContent = "Couldn’t export the canvas.";
  }
});

document.querySelector("#open-image").addEventListener("click", () => imageInput.click());
document.querySelector("#open-project").addEventListener("click", () => projectInput.click());
imageInput.addEventListener("change", async () => {
  const file = imageInput.files[0];
  if (!file) return;
  try {
    await placeImage(await readPng(file));
    status.textContent = "Image opened.";
  } catch (error) {
    status.textContent = error.message;
  } finally {
    imageInput.value = "";
  }
});
projectInput.addEventListener("change", async () => {
  const file = projectInput.files[0];
  if (!file) return;
  try {
    if (file.size > MAX_PROJECT_BYTES) throw new Error();
    const scene = JSON.parse(await file.text());
    if (scene?.format !== 1 || typeof scene.image !== "string" ||
        !scene.image.startsWith(PNG_DATA_PREFIX) ||
        !Number.isFinite(scene.x) || !Number.isFinite(scene.y)) {
      throw new Error();
    }
    await placeImage(scene.image, {x: scene.x, y: scene.y});
    status.textContent = "Project opened.";
  } catch {
    status.textContent = "Couldn’t open that Magic Hour Canvas project.";
  } finally {
    projectInput.value = "";
  }
});

const retrieveButton = document.querySelector("#retrieve-image");
retrieveButton.addEventListener("click", async () => {
  retrieveButton.disabled = true;
  status.textContent = "Retrieving the approved image…";
  try {
    const request = await fetch("/retrieve", {method: "POST"});
    if (!request.ok) throw new Error();
    const response = await fetch("/source.png");
    if (!response.ok) throw new Error();
    await placeImage(await readPng(await response.blob()));
    status.textContent = "Approved Magic Hour image loaded.";
  } catch {
    status.textContent = "Couldn’t retrieve the approved image.";
  }
});
