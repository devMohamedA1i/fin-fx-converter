# fin-fx-converter

Multi-currency exchange-rate table with base triangulation, historical lookups (latest on-or-before), and bid/ask spread math in Decimal. Built with Python for fintech, ledgers, pricing, and risk mathematics, it is designed to run locally and be exercised entirely offline in tests.

## Problem

Cross rates must triangulate through the base consistently, and historical conversions need the rate actually in effect. This converter does both with Decimal precision.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Convert with the demo table:

```bash
fin-fx-converter 100 USD EUR --json
```

3. Apply a 50 bps spread:

```bash
fin-fx-converter 100 EUR GBP --spread-bps 50
```

## Architecture

Rates are units per 1 base currency. Conversion computes `amount * rate[to] / rate[from]`, optionally discounted by `spread_bps`. History snapshots layer over current rates by latest available date ≤ requested date.

## Usage

```python
from fin_fx_converter import FxConverter

fx = FxConverter({"EUR": "0.92"})
print(fx.convert(100, "USD", "EUR"))
```

CLI flags: positional `amount from to`, `--rates JSON`, `--spread-bps`, `--date`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
