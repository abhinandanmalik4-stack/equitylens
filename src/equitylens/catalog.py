"""Instrument identity is independent of the data provider and UI."""

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Instrument:
    symbol: str
    name: str
    sector: str
    exchange: str = "NSE"
    currency: str = "INR"
    country: str = "IN"

    def __post_init__(self):
        for label in ("symbol", "name", "sector", "exchange", "currency", "country"):
            value = getattr(self, label)
            if not isinstance(value, str) or not value.strip() or value != value.strip() or any(ord(c) < 32 for c in value):
                raise ValueError(f"Instrument {label} must be nonempty text without surrounding whitespace or control characters.")
        if not re.fullmatch(r"[A-Z]{3}", self.currency) or not re.fullmatch(r"[A-Z]{2}", self.country):
            raise ValueError("Use uppercase three-letter currency and two-letter country codes.")
        if ":" in self.symbol or ":" in self.exchange:
            raise ValueError("Instrument symbol and exchange cannot contain the identity separator ':'.")

    @property
    def key(self) -> str:
        return f"{self.exchange}:{self.symbol}"


# A demo universe, not a claim of current listing status or provider coverage.
INSTRUMENTS = (
    Instrument("RELIANCE", "Reliance Industries", "Diversified"),
    Instrument("TCS", "Tata Consultancy Services", "Information technology"),
    Instrument("INFY", "Infosys", "Information technology"),
    Instrument("HDFCBANK", "HDFC Bank", "Banking"),
    Instrument("ICICIBANK", "ICICI Bank", "Banking"),
    Instrument("ITC", "ITC", "Consumer goods"),
    Instrument("LT", "Larsen & Toubro", "Engineering"),
    Instrument("SUNPHARMA", "Sun Pharmaceutical Industries", "Healthcare"),
    Instrument("TITAN", "Titan Company", "Consumer discretionary"),
    Instrument("MARUTI", "Maruti Suzuki India", "Automotive"),
)


def search_instruments(query: str = "") -> tuple[Instrument, ...]:
    query = query.strip().casefold()
    if ":" in query:
        return tuple(i for i in INSTRUMENTS if i.key.casefold() == query)
    return tuple(i for i in INSTRUMENTS if query in f"{i.symbol} {i.name} {i.sector}".casefold())


def get_instrument(key: str) -> Instrument:
    if not isinstance(key, str):
        raise ValueError("Instrument key must be text.")
    normalized = key.strip().casefold()
    for instrument in INSTRUMENTS:
        if instrument.key.casefold() == normalized:
            return instrument
    raise ValueError(f"Unsupported instrument: {key}")
