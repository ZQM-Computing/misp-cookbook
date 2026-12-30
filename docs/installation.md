# Installation and runtime prerequisites

## Offline pattern

The bundled MISP event fixture is parsed using Python's standard library. It does not require Docker, a MISP server, secrets, browser, or network access:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional private MISP deployment

The README describes a historical Docker deployment on a private host and explicitly requires five secret environment variables before Compose execution. This repository does not provide a self-contained, version-pinned Compose deployment contract in its README. Do not run `docker compose up` based on an incomplete or guessed environment.

For a live instance, use the official [MISP installation documentation](https://www.misp-project.org/), select the supported release and matching Docker deployment, and record every image tag/digest, required environment variable, volume, port, and upgrade procedure. Resolve the documented Authorization-header proxy patch against the exact upstream image/release; do not silently apply an unreviewed patch after updates.

Keep the UI bound to localhost/private network, use generated unique secrets, and never commit secret values. Do not connect production feeds or share real indicators as part of cookbook installation verification.

**Status: offline fixture runnable; MISP service install, proxy patch compatibility, and live API behavior remain unverified.**
