import json
from unittest.mock import MagicMock

import pytest

from tests.support import offline_client_config
from tigeropen.common.consts import Market, OptionAnalysisPeriod
from tigeropen.common.exceptions import ApiException
from tigeropen.quote.quote_client import QuoteClient
from tigeropen.quote.request.option_analytics import OptionExpiryAnalysisQuery, OptionGexExpiry, OptionGexQuery

pytestmark = pytest.mark.unit
EXPIRY = 1792785600000


@pytest.fixture
def client(monkeypatch):
    result = QuoteClient(offline_client_config(), is_grab_permission=False)
    post = MagicMock()
    monkeypatch.setattr('tigeropen.tiger_open_client.do_post', post)
    return result, post


def serve(post, data, code=0):
    post.return_value = json.dumps({'code': code, 'message': 'response', 'data': data}).encode()


def assert_request(post, method, biz_content):
    params = post.call_args.args[3]
    assert params['method'] == method
    assert params['version'] == '1.0'
    assert json.loads(params['biz_content']) == biz_content


def test_option_gex(client):
    quote_client, post = client
    expiry = {'symbol': 'SPXW', 'expiry': EXPIRY, 'isMonth': False, 'periodTag': 'quarter'}
    serve(post, [{
        'symbol': '.SPX', 'allExpiries': [expiry], 'items': [{
            'selectExpiries': [expiry], 'stockPrice': 5820.5, 'spotGex': -545.03,
            'bars': [{'strike': '5800.0', 'callGex': 120.5, 'putGex': 791.38}],
            'curve': [{'strike': '5820.5', 'totalGex': -545.03}],
        }],
    }, {'symbol': 'AAPL'}])

    results = quote_client.get_option_gex([
        OptionGexQuery('.SPX', [OptionGexExpiry('SPXW', EXPIRY)], include_expiry_dates=True),
        OptionGexQuery('AAPL'),
    ], market=Market.US)

    assert_request(post, 'option_gex', {'market': 'US', 'items': [
        {'symbol': '.SPX', 'include_expiry_dates': True, 'items': [{'symbol': 'SPXW', 'expiry': EXPIRY}]},
        {'symbol': 'AAPL'},
    ]})
    gex = results[0]
    assert gex.all_expiries[0].is_month is False
    assert gex.all_expiries[0].period_tag == 'quarter'
    aggregate = gex.items[0]
    assert aggregate.select_expiries[0].expiry == EXPIRY
    assert aggregate.stock_price == 5820.5
    assert aggregate.spot_gex == -545.03
    assert aggregate.gamma_flip is None
    assert aggregate.bars[0].put_gex == 791.38
    assert aggregate.curve[0].total_gex == -545.03
    assert results[1].items is None


def test_option_volume_distribution(client):
    quote_client, post = client
    serve(post, [{
        'symbol': 'AAPL', 'expiry': EXPIRY, 'periodTag': 'week',
        'allExpiries': [{'symbol': 'AAPL', 'expiry': EXPIRY, 'isAdjustedOption': True}],
        'items': [[{'strike': '240.0', 'right': 'call', 'volume': 0, 'openInt': 8300},
                   {'strike': '240.0', 'right': 'put', 'volume': 980, 'openInt': 6100}]],
    }])

    results = quote_client.get_option_volume_distribution([
        OptionExpiryAnalysisQuery('AAPL', period=OptionAnalysisPeriod.FIFTY_TWO_WEEK,
                                  default_expiry_order=1, include_expiry_dates=True, delay=False),
    ], delay=False)

    assert_request(post, 'option_volume_distribution', {'delay': False, 'items': [
        {'symbol': 'AAPL', 'period': '52week', 'default_expiry_order': 1,
         'include_expiry_dates': True, 'delay': False},
    ]})
    assert results[0].period_tag == 'week'
    assert results[0].all_expiries[0].is_adjusted_option is True
    (call, put), = results[0].items
    assert (call.strike, call.right, call.volume, call.open_int) == ('240.0', 'call', 0, 8300)
    assert (put.right, put.open_int) == ('put', 6100)


def test_option_max_pain(client):
    quote_client, post = client
    serve(post, json.dumps([{
        'symbol': 'AAPL', 'expiry': EXPIRY, 'maxPainStrike': '240.0',
        'bars': [{'strike': '240.0', 'callPayout': 120000.0, 'putPayout': 80000.0, 'totalPayout': 200000.0}],
    }]))
    queries = [OptionExpiryAnalysisQuery('AAPL', expiry=EXPIRY)]

    results = quote_client.get_option_max_pain(queries)

    assert_request(post, 'option_max_pain', {'items': [{'symbol': 'AAPL', 'expiry': EXPIRY}]})
    assert results[0].max_pain_strike == '240.0'
    assert results[0].bars[0].total_payout == 200000.0
    assert results[0].all_expiries is None

    serve(post, [])
    assert quote_client.get_option_max_pain(queries) == []
    serve(post, None, code=1000)
    with pytest.raises(ApiException):
        quote_client.get_option_max_pain(queries)
