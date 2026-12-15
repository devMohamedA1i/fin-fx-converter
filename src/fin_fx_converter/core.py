"""Multi-currency FX conversion with triangulation, history, and spreads."""

from __future__ import annotations

from decimal import ROUND_HALF_EVEN, Decimal


class FxConverter:
    def __init__(self, rates, base="USD"):
        """rates: units of currency per 1 base, e.g. {'EUR': '0.92'}."""
        self.base = str(base).upper()
        self.rates = {str(k).upper(): Decimal(str(v)) for k, v in (rates or {}).items()}
        self.rates[self.base] = Decimal("1")
        self.history = {}

    def add_history(self, date, rates):
        self.history[str(date)] = {
            str(k).upper(): Decimal(str(v)) for k, v in (rates or {}).items()
        }
        return self

    def _rates_for(self, on_date=None):
        if on_date is None:
            return self.rates
        available = sorted(d for d in self.history if d <= str(on_date))
        if not available:
            raise ValueError(f"no historical rates on or before {on_date}")
        chosen = available[-1]
        merged = dict(self.rates)
        merged.update(self.history[chosen])
        merged[self.base] = Decimal("1")
        return merged

    def rate(self, from_currency, to_currency, on_date=None, spread_bps=0):
        rates = self._rates_for(on_date)
        src, dst = str(from_currency).upper(), str(to_currency).upper()
        if src not in rates or dst not in rates:
            raise ValueError(f"unknown currency in {src}->{dst}")
        cross = rates[dst] / rates[src]
        if spread_bps:
            cross *= Decimal(1) - Decimal(str(spread_bps)) / Decimal(10000)
        return cross

    def convert(self, amount, from_currency, to_currency, on_date=None, spread_bps=0):
        rate = self.rate(from_currency, to_currency, on_date, spread_bps)
        result = (Decimal(str(amount)) * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
        return {
            "amount": float(Decimal(str(amount))),
            "from": str(from_currency).upper(),
            "to": str(to_currency).upper(),
            "rate": float(rate),
            "converted": float(result),
            "spread_bps": spread_bps,
            "as_of": str(on_date) if on_date else "latest",
        }
