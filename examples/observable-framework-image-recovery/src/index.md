# Magic Hour Asset Review

<div class="card">

## Completed artwork

```js
const artwork = FileAttachment("magic-hour-image.png");
display(await artwork.image({width: 640, alt: "Recovered Magic Hour artwork"}));

const download = document.createElement("a");
download.href = await artwork.url();
download.download = artwork.name;
download.textContent = "Download PNG";
display(download);
```

</div>
