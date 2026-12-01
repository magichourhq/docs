# Recover a Magic Hour texture in the Blockbench web editor

Recover an existing PNG as an editable texture. The local host uses the signed-in Magic Hour CLI. The browser sends a local recovery code and the project ID to the host.

1. With Node.js 24, in a checkout of [Blockbench 5.2.4](https://github.com/JannisX11/blockbench/tree/v5.2.4), run `npm install` and `npm run build-web` to build the stock web editor.
2. Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases) and sign in with `mh login` on the same machine. With Python 3.9 or later, run `python3 serve.py /path/to/blockbench --port 8765`.
3. Open the printed URL in a dedicated Chromium profile that can reach only that local address. Keep the browser sandbox enabled. In **File → Plugins**, choose **Load Plugin from File** and open `magic_hour_web_texture.js`.
4. Open a model and choose **File → Recover Magic Hour Texture**. Enter a completed Magic Hour image project ID and the local recovery code printed by the server.
5. Save as a `.bbmodel` with **Embed Textures** enabled, then reopen it in Blockbench to edit the saved texture. Stop the local server when you finish.

On Linux, launch your dedicated profile with `--disable-background-networking`, `--proxy-server=http://127.0.0.1:9` and `'--proxy-bypass-list=<-loopback>;127.0.0.1:8765'`. Leave port 9 unused.

The recovery action handles one completed PNG through the Magic Hour API. Use the same port each time to keep the plug-in installed in the same browser profile. The local recovery code stops working when the server exits.
