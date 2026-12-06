# Recover a Magic Hour PNG in Spring Integration

The `recoverImage` message flow takes a completed Magic Hour project ID, downloads its PNG through the signed-in Magic Hour CLI, and returns the output path. This starts no generation.

Install Java 21 or newer, Maven, and the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases/tag/v0.0.16). Sign in with `mh login`.

From this directory, run the following commands with the ID of a completed project that produced one PNG.

```sh
mvn -q compile dependency:build-classpath -Dmdep.outputFile=target/classpath.txt &&
  java -cp "target/classes:$(cat target/classpath.txt)" ai.magichour.integrations.CompletedImageFlow COMPLETED_IMAGE_PROJECT_ID
```

Open the reported `image.png`. Each run writes to a fresh local folder, so you can use the same project ID again.

Verified with Spring Integration 7.1.1, Java 21, and Magic Hour CLI 0.0.16 on Linux ARM64. The saved image downloaded successfully and opened as a 640 x 640 PNG.
