# truegreen-demo

Minimal standalone repository demonstrating [GunaPalanivel/truegreen](https://github.com/GunaPalanivel/truegreen) as a zero-config drop-in Chainguard Check.

`.chainguard/ci/truegreen.yaml` is copied unmodified from `GunaPalanivel/truegreen` (same SHA-256). No project-specific check configuration, API keys, or network egress are used.

## Local test

```bash
python -m pytest -v
```

## License

[MIT](LICENSE) - Copyright (c) 2026 Guna Palanivel.
