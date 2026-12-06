import json
from unittest.mock import MagicMock

import pandas as pd
import pytest

from tests.support import offline_client_config
from tigeropen.common.consts import Language, SecurityType
from tigeropen.quote.quote_client import QuoteClient

pytestmark = pytest.mark.unit


@pytest.fixture
def quote_client(monkeypatch):
    client = QuoteClient(offline_client_config(), is_grab_permission=False)
    fetch = MagicMock(return_value={'code': 0, 'data': [{'symbol': 'AAPL', 'latestPrice': 150.0}]})
    monkeypatch.setattr(client, '_QuoteClient__fetch_data', fetch)
    return client, fetch


@pytest.mark.parametrize('include_overnight', [None, False, True])
def test_optional_overnight_parameter_and_hour_trading_are_independent(quote_client, include_overnight):
    client, fetch = quote_client
    client.get_stock_briefs(['AAPL'], include_hour_trading=True, include_overnight=include_overnight)
    request = fetch.call_args.args[0].get_params()
    params = json.loads(request['biz_content'])
    assert request['method'] == 'quote_real_time'
    assert params['include_hour_trading'] is True
    assert ('include_overnight' in params) == (include_overnight is not None)
    if include_overnight is not None:
        assert params['include_overnight'] is include_overnight
    assert 'includeOvernight' not in params


def test_existing_positional_arguments_still_bind_to_language_and_security_type(quote_client):
    client, fetch = quote_client
    client.get_stock_briefs(['AAPL'], True, Language.en_US, SecurityType.STK)
    params = json.loads(fetch.call_args.args[0].get_params()['biz_content'])
    assert params['symbols'] == ['AAPL']
    assert params['include_hour_trading'] is True
    assert params['lang'] == 'en_US'
    assert params['sec_type'] == 'STK'
    assert 'include_overnight' not in params


def test_overnight_snapshot_is_flattened_without_symbol_or_bid_ask_columns(quote_client):
    client, fetch = quote_client
    fetch.return_value = {'code': 0, 'data': [{
        'symbol': 'AAPL', 'latestPrice': 150.0,
        'askPrice': 152.6, 'askSize': 20, 'bidPrice': 152.4, 'bidSize': 30,
        'hourTrading': {'tag': 'after hours', 'latestPrice': 151.0},
        'overnightTrading': {
            'symbol': 'ignored', 'latestPrice': 152.5, 'preClose': 150.0,
            'volume': 1000, 'amount': 152500.5, 'change': 2.5, 'changeRate': 0.0167,
            'amplitude': 0.02, 'timestamp': 1700000000000, 'tradingStatus': 5,
            'askPrice': 999.0, 'askSize': 999, 'bidPrice': 998.0, 'bidSize': 998,
        },
    }]}
    frame = client.get_stock_briefs(['AAPL'], include_overnight=True)
    row = frame.iloc[0]
    assert row['symbol'] == 'AAPL'
    assert row['latest_price'] == 150.0
    assert row['ask_price'] == 152.6
    assert row['ask_size'] == 20
    assert row['bid_price'] == 152.4
    assert row['bid_size'] == 30
    assert row['hour_trading_tag'] == 'after hours'
    assert row['hour_trading_latest_price'] == 151.0
    expected = {
        'overnight_trading_latest_price': 152.5,
        'overnight_trading_pre_close': 150.0,
        'overnight_trading_volume': 1000,
        'overnight_trading_amount': 152500.5,
        'overnight_trading_change': 2.5,
        'overnight_trading_change_rate': 0.0167,
        'overnight_trading_amplitude': 0.02,
        'overnight_trading_timestamp': 1700000000000,
        'overnight_trading_trading_status': 5,
    }
    assert {column for column in frame.columns if column.startswith('overnight_trading_')} == set(expected)
    for column, value in expected.items():
        assert row[column] == value
    assert 'overnight_trading' not in frame.columns


def test_new_overnight_fields_are_preserved_without_overwriting_outer_values(quote_client):
    client, fetch = quote_client
    fetch.return_value = {'code': 0, 'data': [{
        'symbol': 'AAPL', 'open': 150.0,
        'overnightTrading': {
            'open': 152.0, 'vwap': 152.5, 'tradeCount': 0, 'extraField': None,
        },
    }]}
    frame = client.get_stock_briefs(['AAPL'], include_overnight=True)
    row = frame.iloc[0]
    assert row['symbol'] == 'AAPL'
    assert row['open'] == 150.0
    assert row['overnight_trading_open'] == 152.0
    assert row['overnight_trading_vwap'] == 152.5
    assert row['overnight_trading_trade_count'] == 0
    assert 'overnight_trading_extra_field' in frame.columns
    assert pd.isna(row['overnight_trading_extra_field'])


def test_zero_values_and_rows_without_night_data_are_preserved(quote_client):
    client, fetch = quote_client
    fetch.return_value = {'code': 0, 'data': [
        {'symbol': 'AAPL', 'overnightTrading': {
            'latestPrice': 0.0, 'volume': 0, 'amount': 0.0, 'change': 0.0, 'tradingStatus': 0,
        }},
        {'symbol': 'MSFT', 'overnightTrading': None},
        {'symbol': '00700'},
    ]}
    frame = client.get_stock_briefs(['AAPL', 'MSFT', '00700'], include_overnight=True)
    assert frame['symbol'].tolist() == ['AAPL', 'MSFT', '00700']
    for column in ['overnight_trading_latest_price', 'overnight_trading_volume',
                   'overnight_trading_amount', 'overnight_trading_change', 'overnight_trading_trading_status']:
        assert frame.iloc[0][column] == 0
        assert pd.isna(frame.iloc[1][column])
        assert pd.isna(frame.iloc[2][column])


@pytest.mark.parametrize('extra', [{}, {'overnightTrading': None}, {'overnightTrading': {}}])
def test_missing_night_data_keeps_the_original_columns(quote_client, extra):
    client, fetch = quote_client
    row = {'symbol': 'AAPL', 'latestPrice': 150.0,
           'hourTrading': {'tag': 'after hours', 'latestPrice': 151.0}}
    row.update(extra)
    fetch.return_value = {'code': 0, 'data': [row]}
    frame = client.get_stock_briefs(['AAPL'])
    assert frame.columns.tolist() == [
        'symbol', 'latest_price', 'hour_trading_tag', 'hour_trading_latest_price',
    ]


def test_dedicated_overnight_endpoint_keeps_flat_symbol_and_bid_ask_fields(quote_client):
    client, fetch = quote_client
    fetch.return_value = {'code': 0, 'data': [{
        'symbol': 'AAPL', 'latestPrice': 152.5,
        'askPrice': 152.6, 'askSize': 20, 'bidPrice': 152.4, 'bidSize': 30,
    }]}
    frame = client.get_quote_overnight(['AAPL'])
    request = fetch.call_args.args[0].get_params()
    assert request['method'] == 'quote_overnight'
    assert 'include_overnight' not in json.loads(request['biz_content'])
    assert frame.iloc[0].to_dict() == {
        'symbol': 'AAPL', 'latest_price': 152.5,
        'ask_price': 152.6, 'ask_size': 20, 'bid_price': 152.4, 'bid_size': 30,
    }
