using System.Net.Http.Headers;
using System.Security.Cryptography;
using System.Text.Json;
using System.Text.RegularExpressions;
using Microsoft.Extensions.Logging.Abstractions;
using OrchardCore.FileStorage.FileSystem;
using OrchardCore.Media.Core;

if (args is ["--help"])
{
    Console.WriteLine("archive PRIVATE_MEDIA_ROOT PROJECT_ID APPROVED_MEDIA_ORIGIN ACCOUNT_ID SHA256 < KEY_FILE");
    Console.WriteLine("reopen PRIVATE_MEDIA_ROOT PROJECT_ID SHA256 OUTPUT_PNG");
    return 0;
}

try
{
    if (args.Length < 3 || !Path.IsPathFullyQualified(args[1]) || !Directory.Exists(args[1]) ||
        !Regex.IsMatch(args[2], @"\A[A-Za-z0-9_-]{1,64}\z"))
        throw new WorkflowException("Use an existing private media directory and the exact project ID. See --help.");

    var physical = new FileSystemStore(args[1], NullLogger<FileSystemStore>.Instance);
    var media = new DefaultMediaFileStore(
        physical, "/media", "", [], [], NullLogger<DefaultMediaFileStore>.Instance);
    var id = args[2];
    string digest;
    var saved = false;
    if (args is ["archive", _, _, var origin, var account, var approvedDigest] &&
        Regex.IsMatch(account, @"\A[A-Za-z0-9_-]{1,64}\z") && Regex.IsMatch(approvedDigest, @"\A[a-f0-9]{64}\z"))
    {
        using var png = await ReadProjectPng(id, origin, account);
        digest = Convert.ToHexStringLower(SHA256.HashData(png));
        if (digest != approvedDigest) throw new WorkflowException("The download does not match the approved image.");
        var name = AssetName(id, digest);
        if (await media.GetFileInfoAsync(name) is null)
        {
            png.Position = 0;
            var path = await media.CreateFileFromStreamAsync(name, png, overwrite: false);
            if (path != name) throw new WorkflowException("Orchard Core returned a different asset path.");
            saved = true;
        }
    }
    else if (args is ["reopen", _, _, var expected, _] && Regex.IsMatch(expected, @"\A[a-f0-9]{64}\z"))
    {
        digest = expected;
    }
    else
    {
        throw new WorkflowException("Use archive or reopen with its required arguments. See --help.");
    }

    var asset = AssetName(id, digest);
    var info = await media.GetFileInfoAsync(asset) ?? throw new WorkflowException("The private asset was not found.");
    await using var stored = await media.GetFileStreamAsync(info);
    using var readback = await ReadPng(stored, CancellationToken.None);
    if (Convert.ToHexStringLower(SHA256.HashData(readback)) != digest)
        throw new WorkflowException("The saved file does not match the original image.");
    if (args is ["reopen", _, _, _, var output])
    {
        await using var destination = File.Open(output, FileMode.CreateNew);
        readback.Position = 0;
        await readback.CopyToAsync(destination);
    }
    Console.WriteLine(JsonSerializer.Serialize(new { projectId = id, asset, sha256 = digest, bytes = readback.Length, saved }));
    return 0;
}
catch (WorkflowException error)
{
    Console.Error.WriteLine(error.Message);
    return 1;
}
catch (Exception error) when (error is HttpRequestException or IOException or JsonException or InvalidOperationException or OperationCanceledException or UnauthorizedAccessException or ArgumentException or KeyNotFoundException)
{
    Console.Error.WriteLine("The approved project or private media store could not be read. Check access and the same asset before retrying.");
    return 1;
}

static string AssetName(string projectId, string digest) => $"magic-hour/{projectId}-{digest}.png";

static async Task<MemoryStream> ReadProjectPng(string id, string origin, string account)
{
    if (!Uri.TryCreate(origin, UriKind.Absolute, out var approved) || approved.Scheme != "https" ||
        approved.UserInfo.Length != 0 || approved.PathAndQuery != "/" || approved.Fragment.Length != 0)
        throw new WorkflowException("Supply the approved HTTPS download origin.");
    if (!Console.IsInputRedirected) throw new WorkflowException("Send the approved key on standard input.");
    var key = Console.ReadLine()?.Trim();
    if (string.IsNullOrEmpty(key) || key.Length > 512 || key.Any(char.IsWhiteSpace))
        throw new WorkflowException("The key on standard input was invalid.");
    using var timeout = new CancellationTokenSource(TimeSpan.FromSeconds(25));
    using var client = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false, UseProxy = false })
    {
        MaxResponseContentBufferSize = 1024 * 1024,
    };
    using var identity = await ReadMagicHourJson(client, "/v1/account", key, timeout.Token);
    if (identity.RootElement.GetProperty("id").GetString() != account)
        throw new WorkflowException("The credential does not match the approved Magic Hour account.");
    using var project = await ReadMagicHourJson(client, $"/v1/image-projects/{id}", key, timeout.Token);
    var item = project.RootElement;
    var downloads = item.GetProperty("downloads");
    if (item.GetProperty("id").GetString() != id || item.GetProperty("status").GetString() != "complete" || downloads.GetArrayLength() != 1)
        throw new WorkflowException("Use a completed project with one PNG download.");
    if (!Uri.TryCreate(downloads[0].GetProperty("url").GetString(), UriKind.Absolute, out var image) ||
        image.UserInfo.Length != 0 || image.Fragment.Length != 0 || image.GetLeftPart(UriPartial.Authority) != approved.GetLeftPart(UriPartial.Authority))
        throw new WorkflowException("The download URL does not match the approved media origin.");
    using var downloaded = await client.GetAsync(image, HttpCompletionOption.ResponseHeadersRead, timeout.Token);
    if (!downloaded.IsSuccessStatusCode || downloaded.Content.Headers.ContentType?.MediaType != "image/png")
        throw new WorkflowException($"The approved media endpoint did not return a PNG (HTTP {(int)downloaded.StatusCode}).");
    await using var contents = await downloaded.Content.ReadAsStreamAsync(timeout.Token);
    return await ReadPng(contents, timeout.Token);
}

static async Task<JsonDocument> ReadMagicHourJson(HttpClient client, string path, string key, CancellationToken cancellation)
{
    using var request = new HttpRequestMessage(HttpMethod.Get, "https://api.magichour.ai" + path);
    request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", key);
    using var response = await client.SendAsync(request, cancellation);
    if (!response.IsSuccessStatusCode)
        throw new WorkflowException($"Magic Hour returned HTTP {(int)response.StatusCode} for {path}.");
    await using var contents = await response.Content.ReadAsStreamAsync(cancellation);
    return await JsonDocument.ParseAsync(contents, cancellationToken: cancellation);
}

static async Task<MemoryStream> ReadPng(Stream source, CancellationToken cancellation)
{
    var image = new MemoryStream();
    var chunk = new byte[8192];
    int length;
    while ((length = await source.ReadAsync(chunk, cancellation)) != 0)
    {
        if (image.Length + length > 10 * 1024 * 1024)
            throw new WorkflowException("The PNG exceeds 10 MiB.");
        image.Write(chunk, 0, length);
    }
    byte[] pngHeader = [137, 80, 78, 71, 13, 10, 26, 10];
    if (image.Length < pngHeader.Length || !image.GetBuffer().AsSpan(0, pngHeader.Length).SequenceEqual(pngHeader))
        throw new WorkflowException("The file did not have a PNG signature.");
    image.Position = 0;
    return image;
}

sealed class WorkflowException(string message) : Exception(message) { }
