import json

from fin_fx_converter import FxConverter
from fin_fx_converter.cli import main


def test_triangulation_and_spread():
    fx = FxConverter({"EUR": "0.92", "GBP": "0.79"})
    eur_gbp = fx.convert(100, "EUR", "GBP")
    assert abs(eur_gbp["converted"] - 85.87) < 0.01
    spread = fx.convert(100, "USD", "EUR", spread_bps=100)
    assert spread["converted"] < fx.convert(100, "USD", "EUR")["converted"]


def test_history_lookup():
    fx = FxConverter({"EUR": "0.92"})
    fx.add_history("2026-01-01", {"EUR": "0.90"})
    fx.add_history("2026-06-01", {"EUR": "0.85"})
    assert fx.convert(100, "USD", "EUR", on_date="2026-03-01")["converted"] == 90.0
    assert fx.convert(100, "USD", "EUR", on_date="2026-07-01")["converted"] == 85.0


def test_cli(capsys):
    assert main(["100", "USD", "EUR", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["converted"] == 92.0
