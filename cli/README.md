# bdusty-cam CLI (`bdusty cam`)

Workstation tool for the bdusty-cam cameras: it turns `~/.dusty/config.toml`
and `~/.dusty/secrets.toml` into each camera's generated `secrets.py` /
`sdkconfig.secrets`, seeds the camera's tuning on the hub, bundles the
MicroPython app, stages builds for pull OTA, and writes the phone app's
`dusty_phone.json`. Standard library only (Python 3.11+).

## Install

As a plugin of the `bdusty` CLI (adds `bdusty cam`):

```sh
uv tool install "bdusty @ git+https://github.com/bdustyorg/bdusty" \
  --with "bdusty-cam @ git+https://github.com/bdustyorg/bdusty-cam#subdirectory=cli"
```

The package registers `cam` under the `bdusty.plugins` entry-point group; the
core calls `bdusty_cam.plugin.register(subparsers)`. The same package also
installs a standalone `bdusty-cam` command with identical flags, and runs
without installing at all:

```sh
python3 cli/bdusty_cam/cli.py --help          # from a checkout
python3 -m bdusty_cam --help                  # with cli/ on PYTHONPATH
```

## Use

```sh
bdusty cam firmware/cameras/n6cam --stage     # generate secrets, bundle, stage for OTA
bdusty cam firmware/cameras/rt1062cam --no-bundle
bdusty cam --phone-json                       # ~/.dusty/dusty_phone.json for the app
```

Configuration lives in `~/.dusty/` (override with `DUSTY_DIR`):
`config.toml` holds `[server]` and one `[camera.<id>]` table per camera id;
`secrets.toml` holds Wi-Fi, hotspot and hub tokens. The hub's working
directory (where per-camera config and staged firmware go) comes from
`SENSORHUB_DIR`, or `[sensorhub] dir = "..."` in `config.toml`.

## Test

```sh
uv run --no-project --with pytest python -m pytest -q cli/tests
```

The firmware generator tests (`firmware/cameras/*/tests/test_dustygen*.py`)
also run this CLI from the checkout (override with `DUSTY_CAM_CLI`).
