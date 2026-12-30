# Publish diagface to the Pebble Appstore

In the Pebble Developer Dashboard, open **Settings → Publish from GitHub Actions** and register repository `yrodiere/diagface`, workflow file `pebble-appstore.yml`, and branch `main` for the owning developer account. [Developer Dashboard](https://developer.repebble.com/dashboard)

After a tagged GitHub release succeeds, the store workflow downloads the PBW from that release run and publishes it using GitHub OIDC. It reads the version from the PBW and replaces the listing screenshots with the committed Time 2 and Duo captures. If store publication fails, correct the registration and rerun the store job.

For manual submission, upload the released PBW in the dashboard under the name **diagface**, with the project's GitHub URL as its source. Use the [description](description.txt), [Time 2 screenshot](emery_diagface.png), and [Duo screenshot](flint_diagface.png).
