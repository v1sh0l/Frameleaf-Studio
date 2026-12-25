# Frameleaf Studio

Turn short scene descriptions into animated shots in a browser. Arrange up to eight shots, adjust camera movement and export a clip without a server, account or API key.

[Watch or download the 10-second demo](docs/journey.webm) · [Example project](examples/journey.json) · [Report a bug](https://github.com/v1sh0l/Frameleaf-Studio/issues)

![Frameleaf Studio showing an alpine train at sunset with a three-shot timeline](docs/editor.png)

## Run locally

1. Choose **Code → Download ZIP** on GitHub and extract the archive.
2. Open **index.html** in desktop Chrome or Edge. The editor, renderer and built-in artwork are embedded in that file. No build step is required.
3. Choose **Open project** and load **examples/journey.json**. Play the train, lake walk and night drive in sequence.
4. Set **Export range → Full timeline**, **Output → WebM** and click **Generate video**. Keep the tab visible. Once the preview appears, click **Download WebM**.

**Save project** downloads editable JSON. It can include embedded reference images. Check the contents before sharing. **Save frame** downloads a PNG. Save your work before closing or refreshing the page.

## Direct a shot

Try each prompt in a separate shot. Select **Film** for the walking character.

| Prompt | Camera | Duration |
| --- | --- | --- |
| Steam train in mountains, sunset, birds | Wide | 3 s |
| Human walking, lake, sunset, birds, tracking | Track | 4 s |
| Car in city, night, rain, tracking | Track | 3 s |

Use **Reference image** to change the scene. Use **Character sheet** to crop a subject and adjust its movement. Choose 16:9, 9:16 or 1:1 before rendering.

## Limits and troubleshooting

- The renderer matches keywords to built-in scenes and motion routines. It cannot synthesize arbitrary subjects from text.
- Shots support 1–60 seconds each. Start with **Low memory** or 360p on smaller devices. Render one shot at a time if a long export fails.
- Auto output depends on browser codecs. If MP4 is unavailable, try WebM. Sound effects require a supported encoder. The bundled demo is silent.
- If a download shows an earlier version, generate again after making edits. A JSON project is separate from the rendered video.

## Development

Edit **index.html** directly. Search for `walkingShot` for the gait animation, `renderReference` for image motion, `splitShots` for prompt timing and `renderVideo` for export. Avoid reformatting the large embedded artwork line.

To test with Python 3 in a development environment, run the following from the project root.

```sh
python -m pip install playwright
python -m playwright install chromium
python tests/smoke.py
```

The test runs the editor offline, saves and reopens a timeline, downloads a WebM, checks playback duration and tests the layout at 390 px. Add `--demo` to regenerate the screenshot and 720p demo. Set CHROME_BIN to use an installed Chromium executable.

For bug reports, include the browser, device, prompt, export settings and reproduction steps. Remove private references before attaching projects.

## License

The repository uses the [MIT License](LICENSE). Only share reference images you have permission to distribute.
