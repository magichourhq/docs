const width = 800;
const height = 450;
const fileInput = document.querySelector("#file");
const open = document.querySelector("#open");
const retrieve = document.querySelector("#retrieve");
const fit = document.querySelector("#fit");
const fill = document.querySelector("#fill");
const save = document.querySelector("#export");
const status = document.querySelector("#status");

class Background extends Phaser.Scene {
  create() {
    this.mode = "fit";
    this.assetNumber = 0;
    open.disabled = false;
    status.textContent = "Retrieve the approved image or open a saved file.";
    retrieve.disabled = false;
    retrieve.addEventListener("click", async () => {
      retrieve.disabled = true;
      open.disabled = true;
      status.textContent = "Retrieving the approved image…";
      try {
        const request = await fetch("/retrieve", {method: "POST"});
        if (!request.ok) throw new Error();
        const response = await fetch("/source.png");
        if (!response.ok) throw new Error();
        const image = await response.blob();
        this.loadBackground(new File([image], "magic-hour-project.png", {type: image.type}));
      } catch {
        open.disabled = false;
        status.textContent = "Couldn’t retrieve the approved image.";
      }
    });
    open.addEventListener("click", () => fileInput.click());
    fileInput.addEventListener("change", () => {
      const file = fileInput.files[0];
      if (file) this.loadBackground(file);
      fileInput.value = "";
    });
    fit.addEventListener("click", () => this.frame("fit"));
    fill.addEventListener("click", () => this.frame("fill"));
    save.addEventListener("click", () => this.exportFrame());
  }

  loadBackground(file) {
    const bytes = URL.createObjectURL(file);
    const key = "background-" + ++this.assetNumber;
    open.disabled = true;
    status.textContent = "Loading " + file.name + "…";
    const finish = () => {
      URL.revokeObjectURL(bytes);
      open.disabled = false;
      this.load.off("loaderror", fail);
      this.load.off("filecomplete-image-" + key, ready);
    };
    const fail = (failure) => {
      if (failure.key !== key) return;
      finish();
      status.textContent = "Phaser could not open this image.";
    };
    const ready = () => {
      finish();
      if (this.background) {
        const oldKey = this.background.texture.key;
        this.background.destroy();
        this.textures.remove(oldKey);
      }
      this.background = this.add.image(width / 2, height / 2, key);
      this.fileName = file.name;
      fit.disabled = fill.disabled = save.disabled = false;
      this.frame(this.mode);
    };
    this.load.on("loaderror", fail);
    this.load.once("filecomplete-image-" + key, ready);
    this.load.image(key, bytes);
    this.load.start();
  }

  frame(mode) {
    this.mode = mode;
    const scaleX = width / this.background.width;
    const scaleY = height / this.background.height;
    this.background.setScale(mode === "fill" ? Math.max(scaleX, scaleY) : Math.min(scaleX, scaleY));
    fit.setAttribute("aria-pressed", String(mode === "fit"));
    fill.setAttribute("aria-pressed", String(mode === "fill"));
    status.textContent = this.fileName + " · " + this.background.width + " × " + this.background.height
      + " source · " + (mode === "fit" ? "Fit" : "Fill") + " · " + width + " × " + height + " scene";
  }

  exportFrame() {
    this.game.renderer.snapshot((image) => {
      const link = document.createElement("a");
      link.href = image.src;
      link.download = "magic-hour-phaser-" + this.mode + ".png";
      link.click();
    }, "image/png");
  }
}

new Phaser.Game({
  type: Phaser.CANVAS,
  parent: "stage",
  width,
  height,
  backgroundColor: "#14252f",
  scene: Background,
});
