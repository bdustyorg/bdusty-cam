# bdusty-cam

Low-power wildlife and trail cameras for the bdusty mesh: the camera firmware,
the BLE phone app that provisions and checks them in the field, the wire
contracts they share, the `bdusty cam` workstation CLI, an experimental camera
hub, and the camera web pages (browser flasher and configurator).

Cameras are optional for a bdusty mesh user; this repo carries the heavy
toolchains (ESP-IDF, the Android SDK) so the core `bdusty` CLI does not have to.

## The cameras

| id | Board | Runtime | Power |
|---|---|---|---|
| `rt1062cam` | OpenMV Cam RT1062 (OV5640) | MicroPython | always on, live |
| `n6cam` | OpenMV N6 (STM32N657, on-board NPU) | MicroPython | wake cycle with deep sleep |
| `xiaocam1` | Seeed XIAO ESP32S3 Sense (OV3660) | ESP-IDF 5.5 | wake cycle, BLE provisioning |

All three follow one device standard (`firmware/docs/camera_standard.md`):
heartbeat, frames with an `X-Meta` header, config pull, pull OTA with
rollback, and a held-button "contact" window for setup.

## Layout

| Path | What |
|---|---|
| `firmware/` | per-camera apps (`cameras/<id>/`), shared runtimes (`runtime/micropython`, `runtime/espidf`), release tooling, docs |
| `phone/` | Android app (Java, no Gradle): BLE provisioning, status, previews |
| `contracts/` | wire contracts (BLE GATT/framing, frame meta, vendored mesh line grammar) and the generator that writes Python, C and Java from them |
| `cli/` | `bdusty cam` (and standalone `bdusty-cam`): config, secrets, bundling, OTA staging |
| `hub/` | **experimental** FastAPI hub that speaks the camera side of the contract |
| `site/` | camera landing page, XIAO browser flasher, configurator, phone guide |
| `tools/` | privacy check, mesh-contract sync |

Mechanical parts and boards (cases, mounts, the N6 LoRa hat) live in
[bdusty-hardware](https://github.com/bdustyorg/bdusty-hardware).

## Install the CLI plugin

Install the core `bdusty` CLI first, then add the camera plugin:

```sh
uv tool install "bdusty @ git+https://github.com/bdustyorg/bdusty" \
  --with "bdusty-cam @ git+https://github.com/bdustyorg/bdusty-cam#subdirectory=cli"
bdusty cam --help
```

From two local checkouts, with both live:

```sh
uv tool install --editable ./bdusty --with-editable ./bdusty-cam/cli
```

`bdusty cam` reads `~/.dusty/config.toml` (one `[camera.<id>]` table per camera)
and `~/.dusty/secrets.toml`; see `cli/README.md`.

## Tests

No board, phone or SDK is needed for the default suite:

```sh
make test             # firmware + contracts + hub + cli
make test-firmware    # pytest (runtime/, cameras/, contract checks) + ESP-IDF host unittests
make test-contracts   # contract tests + generated files up to date
make test-hub         # creates hub/.venv with uv, runs the hub tests
make test-cli         # plugin tests, entry point, bdusty-cam --help
make test-phone       # phone host tests (JDK 17)
make site-check       # validate site pages and the pinned firmware
make privacy          # run before every push
```

Building firmware: `firmware/README.md` (xiaocam1 builds in the
`espressif/idf:release-v5.5` container with podman or docker; the OpenMV
cameras are MicroPython bundles). Building the app: `phone/README.md`.

## Changing a contract

Contracts follow an N-1 rule: a receiver must accept version N before any
sender emits it, so receivers ship first (core, then hub, then firmware,
then phone, then site), and changes are additive by default. Edit the TOML
under `contracts/`, run `make contracts`, and see `contracts/README.md`. The
mesh line grammar is owned by the bdusty core repo; `make sync-mesh` copies it
in from a sibling `../bdusty` checkout (or `$DUSTY_CORE`).

## License

MIT, see `LICENSE`.
