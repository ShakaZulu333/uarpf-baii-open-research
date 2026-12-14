# Optimizing and Embedding Video in a GitHub README

<!-- PUBLIC TECHNICAL GUIDE — intentionally excludes personal and account information -->

## Purpose

This guide documents a repeatable way to reduce an MP4 video's file size while retaining a clear viewing experience, then make the video accessible from a GitHub README through a browser-based player.

The procedure is written for reuse. It contains no personal identity, account, network, device, or private-environment details.

## Example outcome

A completed optimization reduced an example video from approximately **257 MB to 16 MB**, a reduction of about **94%**. The resulting video was viewed in the published player and its quality was judged visually comparable to the original for the intended presentation.

These figures are an example outcome, not a guaranteed result. Compression depends on duration, motion, source quality, frame rate, and encoding settings.

## 1. Prepare the source

1. Work from a copy of the original video and retain the untouched source separately until the new file has been checked.
2. Confirm the source format, dimensions, frame rate, duration, and audio streams.
3. Use MP4 with H.264 video and AAC audio for broad browser compatibility.
4. Decide whether the original resolution is necessary. Avoid reducing resolution unless the display size or bandwidth target justifies it.

Inspect a source file with:

```bash
ffprobe -v error -show_entries format=duration,size,bit_rate \
  -show_entries stream=codec_name,width,height,r_frame_rate \
  -of default=noprint_wrappers=1 input.mp4
```

## 2. Compress with FFmpeg

A practical starting point for a 1080p web video is:

```bash
ffmpeg -i input.mp4 \
  -c:v libx264 -preset slow -crf 24 \
  -c:a aac -b:a 128k \
  -movflags +faststart \
  output-web.mp4
```

What the options do:

- `libx264`: encodes video using H.264.
- `-preset slow`: spends more encoding time to improve compression efficiency.
- `-crf 24`: sets constant-quality encoding. Lower values preserve more detail and produce larger files; higher values produce smaller files with more visible loss. Test a short sample and adjust as needed.
- `-c:a aac -b:a 128k`: encodes broadly compatible AAC audio at a practical bitrate for spoken-word and general presentation.
- `-movflags +faststart`: moves MP4 metadata toward the beginning of the file so playback can begin before the entire file is downloaded.

If the result is too large, test a slightly higher CRF. If visible artifacts appear, test a lower CRF. Do not assume one CRF value will suit every source. Preserve the source frame rate unless there is a clear reason to change it.

## 3. Compare and inspect the result

Check the output's size and media properties:

```bash
ls -lh input.mp4 output-web.mp4
ffprobe -v error -show_entries format=duration,size \
  -show_entries stream=codec_name,width,height,r_frame_rate \
  -of default=noprint_wrappers=1 output-web.mp4
```

Then watch the output from beginning to end, paying particular attention to:

- Fine detail, text, faces, and gradients.
- Fast movement and scene transitions.
- Audio clarity, synchronization, and volume.
- Playback start time and seeking.

Compare the original and compressed versions on the same display where possible. File-size reduction alone is not proof of acceptable quality.

## 4. Publish the video and provide a player

Keep the video in a repository location intended for public web assets. Avoid committing source footage, temporary renders, or unrelated files when only the optimized copy is needed.

A simple HTML5 player page can be created as a separate file, for example `video.html`:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Video</title>
  <style>
    body {
      margin: 0;
      padding: 1.5rem;
      background: #101827;
      color: #f4f7fb;
      font-family: system-ui, sans-serif;
    }
    main {
      max-width: 960px;
      margin: 0 auto;
    }
    video {
      display: block;
      width: 100%;
      height: auto;
      background: #000;
    }
  </style>
</head>
<body>
  <main>
    <video controls playsinline preload="metadata">
      <source src="assets/output-web.mp4" type="video/mp4">
      Your browser does not support HTML video.
    </video>
  </main>
</body>
</html>
```

Adjust the relative source path to match the repository's public asset layout. Keep the player responsive and include native controls. Do not enable autoplay with sound.

Publish the page and video through GitHub Pages. Confirm that both the page and media asset are publicly reachable over HTTPS. A README can then link directly to the player page:

```markdown
[Watch the video](https://example.github.io/project/video.html)
```

Replace the example address with the published Pages address for the project. If using another GitHub-supported video-hosting method, link to its actual public player or media URL and test it in the target README renderer. A plain Markdown link is a reliable fallback when embedded HTML is sanitized or unsupported.

## 5. Add the link to the README

Place the video link where readers will naturally encounter it, near the introduction or relevant section. Keep the link label descriptive. If the README renderer supports the chosen embed method, test the rendered result; otherwise use the dedicated player page linked above.

After publishing, test the README link in a signed-out or private browsing session to confirm that public visitors can access it without authentication.

## 6. Privacy and release checks

Before committing or publishing, inspect the files and documentation for unintended disclosures. Public technical documentation must not contain:

- Personal names, usernames, email addresses, or account identifiers.
- IP addresses, precise locations, or network details.
- Private local paths, device identifiers, or environment fingerprints.
- Credentials, access tokens, keys, recovery codes, or secrets.
- Private repository names, links, or internal connection details.
- Metadata or comments that reveal information not intended for public release.

Use generic filenames and example URLs in reusable documentation. Review the actual video and its metadata separately; compression does not automatically remove identifying visual or audio content.

## 7. Completion checklist

- [ ] Original source retained until output review is complete.
- [ ] Optimized MP4 uses browser-compatible video and audio codecs.
- [ ] Resolution and frame rate remain appropriate for the content.
- [ ] Output has been watched and audio checked.
- [ ] File-size reduction has been measured.
- [ ] Public player page and media asset load over HTTPS.
- [ ] README link opens the player for a public visitor.
- [ ] No personal, account, network, device, credential, or private-environment information is included in the published material.

## Lessons

The most useful result is not the smallest possible file; it is the smallest file that still delivers an acceptable viewing experience. Test the encoded video rather than judging quality from bitrate or file size alone. A dedicated HTML5 player page also provides a predictable viewing destination when a README renderer does not support direct video embedding.
