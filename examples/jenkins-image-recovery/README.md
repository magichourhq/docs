# Archive a completed Magic Hour image with Jenkinsfile Runner

Recover the original PNG from a completed Magic Hour image project. Jenkinsfile Runner archives the image and saves a fingerprint in its build record. The Magic Hour API call reads an existing project and uses no generation credits.

Use Docker on Linux ARM64 and Python 3. Start with a private checkout owned by your unprivileged Linux user. Choose a completed image project with one PNG. Keep your Magic Hour API key in a separate file you own with permissions `0600`.

```bash
cd examples/jenkins-image-recovery
umask 077
mkdir -p workspace workspace-tmp jenkins-home
MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  python3 ../bentoml/recover_magic_hour.py
```

Run the pipeline in the same checkout. It receives the downloaded image through a read-only mount. The API key stays on the host.

```bash
image=ghcr.io/jenkinsci/jenkinsfile-runner@sha256:b7fbf963190017ed8b4d02486022058e27b8c70c2d251095ed10c374f846b1a1
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges=true \
  --user "$(id -u):$(id -g)" --cpus 2 --memory 5g --memory-swap 5g \
  -e HOME=/build -e JAVA_TOOL_OPTIONS=-XX:MaxRAMPercentage=55 \
  -v "$PWD/Jenkinsfile:/workspace/Jenkinsfile:ro" \
  -v "$PWD/workspace:/build" -v "$PWD/workspace-tmp:/build@tmp" \
  -v "$PWD/jenkins-home:/jenkins-home" -v "$PWD/output:/handoff:ro" \
  "$image" --runHome /jenkins-home --job-name magic-hour-image --build-number 1
```

Reopen the archived PNG at `jenkins-home/jobs/magic-hour-image/builds/1/archive/magic-hour-image.png`. To review it again, open that same build's artifact. Use a fresh checkout for a different project.
