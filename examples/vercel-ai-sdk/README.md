# Magic Hour provider for Vercel AI SDK

## Install

For new projects, install the [published provider](https://www.npmjs.com/package/@magichourhq/ai-sdk-provider) with Node.js 22 or newer.

```sh
npm install @magichourhq/ai-sdk-provider ai@7
```

Follow the [Vercel AI SDK guide](https://docs.magichour.ai/integration/vercel-ai-sdk) to estimate credits, create an image and animate it. To recover an accepted project, use its saved ID. The [provider repository](https://github.com/magichourhq/ai-sdk-provider) lists the current models and options.

## Reproduce the 0.1.1 example

This directory preserves the earlier implementation. The instructions, supported models and validation below apply to [version 0.1.1](https://github.com/magichourhq/docs/releases/tag/ai-sdk-provider-v0.1.1). Its generation example spends credits on both the image and video.

```sh
npm install https://github.com/magichourhq/docs/releases/download/ai-sdk-provider-v0.1.1/magichourhq-ai-sdk-provider-0.1.1.tgz ai@7.0.148
```

To build the package locally, start at the root of the docs repository.

```sh
cd examples/vercel-ai-sdk
npm ci
npm run build
npm pack
```

Copy `magichourhq-ai-sdk-provider-0.1.1.tgz` into your application's root directory. From that directory, install the package.

```sh
npm install ./magichourhq-ai-sdk-provider-0.1.1.tgz ai@7.0.148
```

The previous [version 0.1.0 GitHub archive](https://github.com/magichourhq/docs/releases/tag/ai-sdk-provider-v0.1.0) remains available unchanged. That archive uses the old import name, `@magichour/ai-sdk-provider`; the examples below use the current company scope.

Requires Node.js 22+. Compatibility was tested with `ai@7.0.148` and `@ai-sdk/provider@4.0.31`. Video APIs are experimental; retest before upgrading.

```ts
import { generateImage, experimental_generateVideo as generateVideo } from "ai";
import { createMagicHour } from "@magichourhq/ai-sdk-provider";

const magichour = createMagicHour({
  // Defaults to process.env.MAGIC_HOUR_API_KEY. Keep this server-side.
  onProjectCreated: ({ id, kind }) => console.log(`Accepted ${kind} project: ${id}`),
});

const { image } = await generateImage({
  model: magichour.image("flux-2-klein"),
  prompt: "A ceramic mug on a clean studio background",
  aspectRatio: "1:1",
  providerOptions: { magichour: { resolution: "640px" } },
  maxRetries: 0,
});

const { video } = await generateVideo({
  model: magichour.video("ltx-2.5"),
  prompt: { image: image.uint8Array, text: "A gentle camera push toward the mug" },
  duration: 1,
  providerOptions: { magichour: { resolution: "480p" } },
  maxRetries: 0,
});
```

For text-to-video, pass a string prompt instead of `{image,text}`. Input images may be binary data, base64, or HTTPS URL strings. Binary images are uploaded with the public file API; the returned asset path is sent to generation. `imageModel` also works with `createProviderRegistry`.

### Supported scope

- Image models: `default`, `flux-2-klein`, `z-image-turbo`, `qwen-image-2.1`.
- Video models: `default`, `ltx-2.5`, `minimax-h3`, `wan-2.2`.
- Image resolution tiers: `640px` (default), `1k`, `2k`. Image `size` maps 640/1024/2048 longest edges to these tiers; the API produces model-supported dimensions, not arbitrary exact pixel sizes.
- Video resolution tiers: `360p`, `480p` (default), `720p`, `1080p`, `4k`. Exact model support, duration limits, plan eligibility, and pricing are enforced by Magic Hour. Video `resolution` maps supported short-edge sizes to tiers.
- Text-to-image and text-to-video aspect ratios: `1:1`, `16:9`, `9:16`. Image-to-video inherits its input ratio; omit `aspectRatio` or use `adaptive`.
- One output per paid API request. The AI SDK batches a larger `n` into multiple requests, each charged separately.
- Seeds, custom FPS, image editing/masks, role-tagged frame inputs, and reference-video inputs are rejected before submission.

`default` follows Magic Hour's current recommendation and may change its cost and behavior. Choose an explicit model and resolution when those need to remain predictable. The example's live image cost 5 credits; its one-second LTX video cost 24 credits on the tested account. Consult current [API pricing](https://docs.magichour.ai/pricing) before larger runs.

### Async jobs and errors

`doGenerate` submits once, polls the matching image/video project collection, and downloads bytes before returning. The default wait timeout is ten minutes; configure `timeoutMs` and `pollIntervalMs` on `createMagicHour`. An abort stops waiting and downloading; it does not cancel an accepted server-side generation.

Persist the ID in `onProjectCreated` before waiting. Errors after acceptance retain `MagicHourError.projectId`. A lost POST response is reported as unknown acceptance. The transport never retries a paid POST, and its errors are not retryable SDK API errors. Set `maxRetries: 0` in application code and avoid wrapping the entire call in another automatic retry.

Use the existing public `GET /v1/image-projects/{id}` or `GET /v1/video-projects/{id}` endpoint to resume retrieval after an interruption. Do not generate again just because waiting failed. Media storage uploads/downloads receive no API bearer token. Signed output URLs are downloaded promptly; no signed URL is returned as the sole durable result.

Image metadata is available at `providerMetadata.magichour.images[0]` (`projectId`, `creditsCharged`); video metadata is at `providerMetadata.magichour`. These are Magic Hour credits, not token usage.

### Checks and example

In `examples/vercel-ai-sdk`, install the dependencies and run the checks. These commands spend no API credits.

```sh
npm ci
npm run check
npm test
npm run build
```

Set `MAGIC_HOUR_API_KEY` and choose **one** example. Each run spends credits.

For an image and a video, run the following command once. It creates `magic-hour-image.png` and animates that image into `magic-hour-video.mp4`.

```sh
npm run example -- --video
```

For an image only, run `npm run example` instead. Running both commands charges you for two images and overwrites the first PNG.

The test suite uses actual AI SDK entrypoints with controlled HTTP. Live image generation and a real binary-upload image-to-video run also passed. See [validation](../../integration/creative-integrations-validation.md).
