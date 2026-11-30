new p5((p) => {
  p.setup = () => {
    p.pixelDensity(1);
    p.createCanvas(320, 320).parent("preview");
    p.noLoop();
    const retrieve = document.querySelector("#retrieve");
    const save = document.querySelector("#save");
    const status = document.querySelector("#status");
    retrieve.onclick = async () => {
      retrieve.disabled = true;
      status.textContent = "Retrieving image";
      try {
        const response = await fetch("/retrieve", { method: "POST" });
        if (!response.ok) throw new Error("Retrieval failed");
        const image = await p.loadImage("/source.png");
        p.image(image, 0, 0, p.width, p.height);
        save.disabled = false;
        status.textContent = "Image ready";
      } catch {
        status.textContent = "Could not retrieve the image";
      }
    };
    save.onclick = () => p.saveCanvas("magic-hour-sketch", "png");
  };
});
