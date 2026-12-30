# diagface

I reimplemented Blockface for my own use, especially to display readings from Pebble plugins. If you’re looking for a neat, well-maintained watchface, I recommend the original [Blockface](https://apps.repebble.com/blockface_68f5327e7d70d40009d21a5a).

The hours sit at the upper left and the minutes at the lower right. Plugins are the intended way to extend the face, so expect fewer built-in settings.

Open the watchface settings in the Pebble mobile app to assign a built-in clock field or an installed plugin’s reading to a row. Each corner has four rows. Combine rows 1–2 or 3–4 to enlarge a reading, and split the pair to restore its individual assignments.

The Clock section previews all nine built-in LECO numeral variants and five additional clock typefaces. Stroke width is independent of the clock typeface. Choose Native, +1 pixel, or +2 pixels. Select **Preview on watch** to try an unsaved style for 30 seconds, or **Save settings** to keep it. The default is LECO Bold 38 with one pixel of extra width.

## Development

Pebble Time 2 (2026), called `emery` in the Pebble SDK, is the primary target. Pebble 2 Duo (`flint`) is the only other supported watch.

```sh
pebble build
pebble install --emulator emery --vnc
```

See the [verification skill](.agents/skills/pebble-verify/SKILL.md) for logs, screenshots and interaction checks, and the [Pebble SDK documentation](https://developer.repebble.com/) for the C API.

### Builds and releases

Pull requests and pushes to main build the watchface and check its default clock on the Time 2 and Duo emulators. Download the PBW from the workflow’s `pebble-build` artifact. Configure the GitHub `release` environment to allow the branch `main` and tags matching `v*`.

After CI passes on `main`, open **Actions → Publish diagface → Run workflow**, select **main**, and enter a version without the `v` (for example, `1.2.0`). The workflow builds the PBW, tags the exact commit it packaged, and publishes the GitHub release. Pushing a version tag such as `v1.2.0` also starts a release. A successful release triggers Pebble Appstore publication of the same bundle. See the [store setup and listing](appstore/README.md).

### Finding your way around

The [watchface](src/c/diagface.c) draws the clock and cached readings. Its [PebbleKit JS companion](src/pkjs/index.js) subscribes to plugin sources and sends updates to the watch. The [bundled settings page](settings.html) discovers sources and edits horizontal assignments through the companion.

Start with the [C watchface tutorial](https://developer.repebble.com/tutorials/watchface-tutorial/part1.md), [button guide](https://developer.repebble.com/guides/events-and-services/buttons.md) or [layer guide](https://developer.repebble.com/guides/user-interfaces/layers.md). For resources, graphics, communication, services, debugging, design or publishing, search the [SDK page index](https://developer.repebble.com/llms.txt). Prefer its Markdown links when reading from the terminal.

## Contributing

This is a hobby project. Issues and pull requests are welcome, though replies and reviews may take time. Feel free to fork it and take it in your own direction.

Licensed under the [Apache License, Version 2.0](LICENSE).
