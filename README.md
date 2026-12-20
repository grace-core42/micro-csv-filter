# micro-csv-filter

> Lightweight Python CLI utility (84d9a0) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/grace-core42/micro-csv-filter.git
cd micro-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "alpha, bravo, quartz"
csv-filter --verbose
```

## Highlights

- Build `0.7.4` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `,` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 grace-core42.
