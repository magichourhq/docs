const canvas = new fabric.Canvas('canvas', {
  width: 752,
  height: 752,
  backgroundColor: '#f7f7f5',
  enableRetinaScaling: false,
});
const byId = id => document.getElementById(id);
const statusLine = byId('status');
const input = byId('file');

function setLoaded(message) {
  byId('save').disabled = false;
  byId('export').disabled = false;
  statusLine.textContent = message;
}

function download(url, name) {
  const anchor = document.createElement('a');
  anchor.href = url;
  anchor.download = name;
  anchor.click();
}

function imageData(blob) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result);
    reader.onerror = () => reject(reader.error);
    reader.readAsDataURL(blob);
  });
}

byId('insert').addEventListener('click', async () => {
  const button = byId('insert');
  button.disabled = true;
  try {
    const response = await fetch('source.png');
    if (!response.ok) throw new Error('Image could not be loaded.');
    const data = await imageData(await response.blob());
    const image = await fabric.FabricImage.fromURL(data, {}, {
      originX: 'left',
      originY: 'top',
      left: 96,
      top: 96,
      scaleX: 0.875,
      scaleY: 0.875,
    });
    canvas.clear();
    canvas.backgroundColor = '#f7f7f5';
    const headline = new fabric.IText('Magic Hour product card', {
      originX: 'left',
      originY: 'top',
      left: 96,
      top: 35,
      fontFamily: 'sans-serif',
      fontSize: 32,
      fontWeight: 'bold',
      fill: '#18283b',
    });
    const caption = new fabric.IText('Image retrieved from Magic Hour', {
      originX: 'left',
      originY: 'top',
      left: 96,
      top: 678,
      fontFamily: 'sans-serif',
      fontSize: 20,
      fill: '#415a73',
    });
    canvas.add(image, headline, caption);
    const frameSize = canvas.getWidth() - 2 * image.left;
    if (Math.max(image.getScaledWidth(), image.getScaledHeight()) > frameSize) {
      image.scale(frameSize / Math.max(image.width, image.height));
      canvas.centerObject(image);
      // Use the same precision for the first export and the reopened canvas.
      const { left, top, scaleX, scaleY } = image.toObject();
      image.set({ left, top, scaleX, scaleY });
    }
    canvas.setActiveObject(image);
    canvas.requestRenderAll();
    setLoaded('Product card ready. Double-click text to edit.');
  } catch (error) {
    statusLine.textContent = error.message;
  } finally {
    button.disabled = false;
  }
});

byId('save').addEventListener('click', () => {
  const blob = new Blob([JSON.stringify(canvas.toJSON())], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  download(url, 'Magic-Hour-canvas.json');
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});

byId('export').addEventListener('click', () => {
  download(canvas.toDataURL({ format: 'png', multiplier: 1 }), 'Magic-Hour-canvas.png');
});

byId('open').addEventListener('click', () => input.click());

input.addEventListener('change', async () => {
  const file = input.files[0];
  if (!file) return;
  try {
    await canvas.loadFromJSON(await file.text());
    canvas.requestRenderAll();
    setLoaded('Canvas opened.');
  } catch (error) {
    statusLine.textContent = error.message;
  } finally {
    input.value = '';
  }
}); 
