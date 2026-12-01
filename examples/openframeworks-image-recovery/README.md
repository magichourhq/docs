# Recover a Magic Hour image in openFrameworks

This example downloads a completed image from your Magic Hour account and saves it as a new PNG through the openFrameworks pixel loader. It uses the original project ID and creates no new generation.

## Set up

Use the [openFrameworks 0.12.2-RC1 Linux ARM64 release](https://github.com/openframeworks/openFrameworks/releases/tag/0.12.2-RC1) with its C++ build dependencies installed. Pick the `of_v0.12.2-RC1_linux_arm64_gcc10_release.tar.gz` archive. Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases) and sign in with `mh login`.

From this example directory, set `OF_ROOT` to the absolute path of your unpacked openFrameworks release. Build the example once.

```sh
OF_ROOT=/absolute/path/to/openFrameworks
app="$OF_ROOT/apps/myApps/MagicHourMedia"
mkdir -p "$OF_ROOT/apps/myApps" &&
  mkdir "$app" &&
  mkdir "$app/src" "$app/bin" &&
  cp Makefile "$app/" &&
  cp src/main.cpp "$app/src/" &&
  (cd "$app" && ARCH=arm64 make --no-print-directory -j2 Release)
```

## Recover an image

Replace `COMPLETED_IMAGE_PROJECT_ID` with the ID of a completed Magic Hour project that produced one PNG. Run these commands from the same example directory.

```sh
result_dir="$(mktemp -d "$PWD/magic-hour-result.XXXXXX")" &&
  mh image download COMPLETED_IMAGE_PROJECT_ID --output "$result_dir/source.png" --timeout 60s &&
  (cd "$app" && ./bin/MagicHourMedia "$result_dir/source.png" "$result_dir/output.png") &&
  printf 'Saved %s\n' "$result_dir/output.png"
```

Open the reported `output.png` to view the result. Run the same command with the same project ID to retrieve the image again in a fresh folder.
