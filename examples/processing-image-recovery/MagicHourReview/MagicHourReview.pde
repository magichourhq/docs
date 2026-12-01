void setup() {
  size(768, 768, JAVA2D);
  PImage source = loadImage("saved-magic-hour.png");
  if (source == null) {
    throw new IllegalStateException("Add the saved Magic Hour PNG to the sketch's data folder.");
  }

  background(245, 244, 240);
  image(source, (width - source.width) / 2.0f, (height - source.height) / 2.0f);
  save("magic-hour-review.png");
  exit();
}
