# Save a Magic Hour image with Orchard Core Media

This .NET 10 command uses the Orchard Core 3.0.1 Media file store. It retrieves one completed PNG from the Magic Hour API, stores it in an existing private media directory, and reads it back. Run it from a private workspace with an approved media directory. Provide your Magic Hour key through standard input from a file only you can read.

```sh
dotnet restore --locked-mode
dotnet run --no-restore -- archive "$PRIVATE_MEDIA_ROOT" "$PROJECT_ID" \
  "$APPROVED_MEDIA_ORIGIN" "$ACCOUNT_ID" "$SHA256" < "$MAGIC_HOUR_KEY_FILE"
dotnet run --no-restore -- reopen "$PRIVATE_MEDIA_ROOT" "$PROJECT_ID" "$SHA256" "$OUTPUT_PNG"
```

The archive command checks the account and the image’s SHA-256 before storing it. The stored name includes the project ID and SHA-256. The reopen command verifies the stored bytes again and writes to a new output file.

[Magic Hour image project API](https://docs.magichour.ai/api-reference/image-projects/get-image-details) · [Orchard Core Media](https://docs.orchardcore.net/en/stable/reference/modules/Media/)
