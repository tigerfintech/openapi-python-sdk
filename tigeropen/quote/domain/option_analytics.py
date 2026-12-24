from dataclasses import dataclass
from typing import List, Optional


@dataclass
class OptionAnalyticsExpiry:
    symbol: Optional[str] = None
    expiry: Optional[int] = None
    is_month: Optional[bool] = None
    period_tag: Optional[str] = None
    is_adjusted_option: Optional[bool] = None


@dataclass
class OptionGexBar:
    strike: Optional[str] = None
    call_gex: Optional[float] = None
    put_gex: Optional[float] = None


@dataclass
class OptionGexCurvePoint:
    strike: Optional[str] = None
    total_gex: Optional[float] = None


@dataclass
class OptionGexAggregate:
    select_expiries: Optional[List[OptionAnalyticsExpiry]] = None
    stock_price: Optional[float] = None
    spot_gex: Optional[float] = None
    gamma_flip: Optional[float] = None
    bars: Optional[List[OptionGexBar]] = None
    curve: Optional[List[OptionGexCurvePoint]] = None


@dataclass
class OptionGex:
    symbol: Optional[str] = None
    all_expiries: Optional[List[OptionAnalyticsExpiry]] = None
    items: Optional[List[OptionGexAggregate]] = None


@dataclass
class OptionVolumeDistributionEntry:
    strike: Optional[str] = None
    right: Optional[str] = None
    volume: Optional[int] = None
    open_int: Optional[int] = None


@dataclass
class OptionVolumeDistribution:
    symbol: Optional[str] = None
    expiry: Optional[int] = None
    period_tag: Optional[str] = None
    stock_price: Optional[float] = None
    all_expiries: Optional[List[OptionAnalyticsExpiry]] = None
    items: Optional[List[List[OptionVolumeDistributionEntry]]] = None


@dataclass
class OptionMaxPainBar:
    strike: Optional[str] = None
    call_payout: Optional[float] = None
    put_payout: Optional[float] = None
    total_payout: Optional[float] = None


@dataclass
class OptionMaxPain:
    symbol: Optional[str] = None
    expiry: Optional[int] = None
    stock_price: Optional[float] = None
    all_expiries: Optional[List[OptionAnalyticsExpiry]] = None
    max_pain_strike: Optional[str] = None
    bars: Optional[List[OptionMaxPainBar]] = None
