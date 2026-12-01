# Recover a Magic Hour image in GIMP

Recover a completed Magic Hour image as an editable layer in the open GIMP document. This plug-in was verified with GIMP 3.0.4 and Magic Hour CLI 0.0.16 on Linux ARM64.

1. Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases) and make sure `mh` is on your `PATH`. Run `mh login` if you aren't already signed in.
2. In GIMP, find your plug-in folder under **Edit → Preferences → Folders → Plug-ins**. Copy the `magic-hour-import` folder into it and run `chmod +x magic-hour-import/magic-hour-import.py` from that folder's parent. Restart GIMP.
3. Open an image. Choose **File → Recover Magic Hour Image as Layer**, enter a completed image project ID from your Magic Hour account, and confirm. The downloaded image appears as a new layer. Save the document as an XCF to keep both layers editable.

Reopen the XCF in GIMP to pick up where you left off. The recovery action also reuses the downloaded image when you enter the same project ID in the same GIMP profile.

Use **File → Import Magic Hour Result as Layer** to add a Magic Hour image you've already downloaded.
