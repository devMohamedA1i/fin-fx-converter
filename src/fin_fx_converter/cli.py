"""CLI for fin-fx-converter."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import FxConverter

DEFAULT_RATES = {"USD": 1, "EUR": 0.92, "GBP": 0.79, "JPY": 155.0}


def build_parser():
    p = argparse.ArgumentParser(
        prog="fin-fx-converter", description="Convert amounts with triangulation and spreads."
    )
    p.add_argument("amount", type=float)
    p.add_argument("from_currency")
    p.add_argument("to_currency")
    p.add_argument("--rates", default=None, help="JSON rates per 1 USD")
    p.add_argument("--spread-bps", type=float, default=0)
    p.add_argument("--date", default=None, help="historical date (demo rates if unset)")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        rates = json.loads(args.rates) if args.rates else DEFAULT_RATES
        converter = FxConverter(rates)
        if args.date:
            converter.add_history(args.date, rates)
        result = converter.convert(
            args.amount,
            args.from_currency,
            args.to_currency,
            on_date=args.date,
            spread_bps=args.spread_bps,
        )
        print(
            json.dumps(result, indent=2)
            if args.json
            else f"{result['amount']} {result['from']} = {result['converted']} "
            f"{result['to']} @ {result['rate']}"
        )
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
