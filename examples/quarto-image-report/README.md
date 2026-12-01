# Review a completed Magic Hour image in Quarto

Render a private HTML report with the original PNG from a completed Magic Hour image project.

Use Linux, Quarto 1.11.9, and Python 3.12. Start with a fresh private checkout for each project and choose one completed image project with one PNG. Keep your existing Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/quarto-image-report
umask 077

MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  quarto render
```

Open `report/image-report.html` in a browser. The report contains the original PNG, so you can reopen it offline. Run `quarto render` again in the same checkout to rebuild the report from the saved PNG. Keep the working folder and report private.
