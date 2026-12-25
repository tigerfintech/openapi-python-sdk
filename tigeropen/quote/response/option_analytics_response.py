from dataclasses import fields

from tigeropen.common.exceptions import ApiException
from tigeropen.common.response import TigerResponse
from tigeropen.common.util.string_utils import underline_to_camel
from tigeropen.quote.domain.option_analytics import (
    OptionAnalyticsExpiry, OptionGex, OptionGexAggregate, OptionGexBar, OptionGexCurvePoint,
    OptionMaxPain, OptionMaxPainBar, OptionVolumeDistribution, OptionVolumeDistributionEntry,
)


class OptionAnalyticsResponse(TigerResponse):
    def parse_results(self, response_content, parse_item):
        if not response_content:
            return []
        self.parse_response_content(response_content)
        if not self.is_success():
            raise ApiException(self.code, self.message)
        return [parse_item(item) for item in self.data] if self.data is not None else []


def _model(model_type, item, **nested):
    values = {field.name: item.get(underline_to_camel(field.name))
              for field in fields(model_type) if field.name not in nested}
    return model_type(**values, **nested)


def _model_list(model_type, items):
    return [_model(model_type, item) for item in items] if items is not None else None


def _parse_gex_aggregate(item):
    return _model(OptionGexAggregate, item,
                  select_expiries=_model_list(OptionAnalyticsExpiry, item.get('selectExpiries')),
                  bars=_model_list(OptionGexBar, item.get('bars')),
                  curve=_model_list(OptionGexCurvePoint, item.get('curve')))


def parse_gex(item):
    aggregates = item.get('items')
    return _model(OptionGex, item,
                  all_expiries=_model_list(OptionAnalyticsExpiry, item.get('allExpiries')),
                  items=[_parse_gex_aggregate(result) for result in aggregates] if aggregates is not None else None)


def parse_volume_distribution(item):
    groups = item.get('items')
    return _model(OptionVolumeDistribution, item,
                  all_expiries=_model_list(OptionAnalyticsExpiry, item.get('allExpiries')),
                  items=[_model_list(OptionVolumeDistributionEntry, group) for group in groups]
                  if groups is not None else None)


def parse_max_pain(item):
    return _model(OptionMaxPain, item,
                  all_expiries=_model_list(OptionAnalyticsExpiry, item.get('allExpiries')),
                  bars=_model_list(OptionMaxPainBar, item.get('bars')))
