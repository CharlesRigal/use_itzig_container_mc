# MC Manager

A Django web interface to run several Minecraft servers in podman containers
(image `docker.io/itzg/minecraft-server`), built for a Raspberry Pi but usable on any Linux box.

> [!WARNING]
> **This project is vibe-coded.** It was written almost entirely by an AI assistant (Claude),
> driven by prompts, for a personal home server. It has been used and tested on one machine only,
> has no automated test suite, and the code was not reviewed line by line.
> Read it before you trust it, keep your own backups, and do not expose the interface to the
> internet without a reverse proxy and proper authentication in front of it.

## Features

- Create, start, stop, restart and delete servers (one `mc-<name>` container per server).
- Basic settings: type (Vanilla, Paper, Fabric, Forge…), version, Java version, memory, max players,
  difficulty, game mode, MOTD, view distance, PvP, online mode, whitelist.
- Optional automatic restart (`--restart unless-stopped`): the server comes back after a crash and
  after the machine reboots, unless it was stopped from the interface.
- Live console: logs pushed to the browser, commands sent through `rcon-cli` without reloading
  the page (↑/↓ for history). RCON connection noise is filtered out.
- Live status for every server (Server-Sent Events, no polling): preparing, starting, ready,
  unresponsive, crashed…
- Monitoring panel: CPU, memory, swap, temperature, players and TPS, with 1/6/24 h history.
- Per-server whitelist, applied immediately if the server is running, plus a default whitelist
  copied into every new server.
- Incremental hot backups (`save-off` / `save-all flush`): hard-link snapshots, only changed files
  take space. List, create (skipped when nothing changed, unless forced), restore (the current
  state is backed up first), delete, streamed `.tar.gz` download, per-server schedule and retention.
- CurseForge modpacks installed without the search endpoint (manifest + exclusions by id),
  plus Modrinth modpacks and mod lists.
- Config file editor with history.
- Optional UPnP port forwarding on the router, renewed automatically.

## How it works

- Settings are environment variables of the itzg image, fixed when the container is created.
  Every start therefore **recreates** the container with the current settings; the world lives in
  `data/servers/<name>` (mounted on `/data`) and is never touched.
- The interface's whitelist is authoritative: `whitelist.json` is rewritten on every start
  (`EXISTING_WHITELIST_FILE=SYNCHRONIZE`).
- `--userns=keep-id`: world files belong to your user, not to a sub-uid.
- Backups go to `data/backups/<name>/`. Re-downloadable files (jars, `libraries`, `logs`) are excluded.
- Runs as a single uvicorn (ASGI) process under a systemd user service.

## Installation

Requirements: Linux with systemd, rootless podman, Python 3.10+ and `python3-venv`.
On Raspberry Pi OS / Debian: `sudo apt install podman python3-venv git`.

```bash
git clone https://github.com/CharlesRigal/use_itzig_container_mc.git mcmanager
cd mcmanager && ./install.sh
```

The script checks the requirements, asks for the port (8000) and the worlds folder
(`/data/minecraft`), creates the Python environment, the database and the admin account,
installs the systemd user service, enables lingering (sudo, once) and pulls the Minecraft image.
It is safe to run again.

| Command | Effect |
|---|---|
| `./install.sh --update` | `git pull`, dependencies, migrations, restart |
| `./install.sh --uninstall` | removes the service; database, worlds and backups are kept |
| `./install.sh --port 8001 --data /path --name other` | other port, folder or service name (several instances) |
| `./install.sh --yes` | no questions (defaults or values from `.install.env`) |

Unattended admin account: `MCM_ADMIN_USER=… MCM_ADMIN_PASSWORD=… ./install.sh --yes`.

Interface: `http://<machine>.local:8000`. Service logs: `journalctl --user -u mcmanager -f`.

## Environment variables (optional)

`MCM_DEBUG=1`, `MCM_SECRET_KEY`, `MCM_ALLOWED_HOSTS`, `MCM_CSRF_ORIGINS`, `MCM_IMAGE`,
`MCM_DATA_ROOT`, `MCM_BACKUP_ROOT`.

## Minecraft EULA

The containers are started with `EULA=TRUE`. By running a server with this tool you accept the
[Minecraft EULA](https://www.minecraft.net/eula) yourself. This project is not affiliated with,
endorsed by or associated with Mojang or Microsoft. Modpacks and mods keep their own licenses.

## License

Released under the [MIT No Attribution](LICENSE) license (MIT-0): do whatever you want with it,
no credit required. The software is provided "as is", without warranty of any kind; the authors
are not liable for any damage, data loss or other problem arising from its use.
