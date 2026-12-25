from dataclasses import dataclass
from typing import List, Optional, Sequence, Union

from tigeropen.common.consts import Market, OPEN_API_SERVICE_VERSION_V1, OptionAnalysisPeriod
from tigeropen.common.consts.params import P_VERSION
from tigeropen.common.util.common_utils import get_enum_value
from tigeropen.quote.request.model import MarketParams


@dataclass
class OptionGexExpiry:
    """Option series symbol and expiration timestamp in milliseconds."""

    symbol: str
    expiry: int

    def to_openapi_dict(self):
        return {'symbol': self.symbol, 'expiry': self.expiry}


@dataclass
class OptionGexQuery:
    """GEX query for a root symbol and optional selected expirations."""

    symbol: str
    expiries: Optional[List[OptionGexExpiry]] = None
    include_expiry_dates: Optional[bool] = None

    def to_openapi_dict(self):
        params = {'symbol': self.symbol}
        if self.expiries is not None:
            params['items'] = [expiry.to_openapi_dict() for expiry in self.expiries]
        if self.include_expiry_dates is not None:
            params['include_expiry_dates'] = self.include_expiry_dates
        return params


@dataclass
class OptionExpiryAnalysisQuery:
    """Volume distribution or Max Pain query for a symbol and optional expiration."""

    symbol: str
    period: Optional[Union[OptionAnalysisPeriod, str]] = None
    expiry: Optional[int] = None
    default_expiry_order: Optional[int] = None
    include_expiry_dates: Optional[bool] = None
    delay: Optional[bool] = None

    def to_openapi_dict(self):
        params = {'symbol': self.symbol, 'period': get_enum_value(self.period), 'expiry': self.expiry,
                  'default_expiry_order': self.default_expiry_order,
                  'include_expiry_dates': self.include_expiry_dates, 'delay': self.delay}
        return {key: value for key, value in params.items() if value is not None}


class OptionAnalyticsParams(MarketParams):
    def __init__(self, items: Sequence[Union[OptionGexQuery, OptionExpiryAnalysisQuery]],
                 market: Optional[Union[Market, str]] = None, delay: Optional[bool] = None):
        super().__init__()
        self.version = OPEN_API_SERVICE_VERSION_V1
        self.market = get_enum_value(market)
        self.items = items
        self.delay = delay

    def to_openapi_dict(self):
        params = super().to_openapi_dict()
        params.pop(P_VERSION, None)  # OpenApiRequest already puts the version in the envelope.
        params['items'] = [item.to_openapi_dict() for item in self.items]
        if self.delay is not None:
            params['delay'] = self.delay
        return params
