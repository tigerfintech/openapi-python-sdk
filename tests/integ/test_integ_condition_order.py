"""Integration tests for explicit conditions on public trade requests."""
import logging
import os
import unittest
from decimal import Decimal

import pytest

from tests.integ._helpers import (
    call_with_rate_limit_handling,
    cancel_order_tolerating_terminal,
    is_trade_permission_error,
    place_order_with_rate_limit_handling,
)
from tests.support import integ_client_config, is_integ_run
from tigeropen.common.consts import OrderConditionType, OrderStatus
from tigeropen.common.exceptions import ApiException
from tigeropen.common.util.contract_utils import stock_contract
from tigeropen.common.util.order_utils import limit_order, limit_order_with_legs, order_leg
from tigeropen.trade.trade_client import TradeClient

logger = logging.getLogger(__name__)
LIMIT_PRICE = 0.01
INITIAL_TRIGGER_PRICE = '999999.0000'
AMENDED_TRIGGER_PRICE = '888888.0000'
COMPLEX_WRITES_ENABLED = os.getenv('TIGER_CONDITIONAL_WRITE_API') == 'true'


@pytest.mark.skipif(not is_integ_run(), reason="requires TIGER_RUN_INTEG=true")
class TestIntegConditionOrder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = integ_client_config()
        cls.client = TradeClient(cls.config, logger=logger)

    def test_preview_conditional_order(self):
        order = self._creation_order([OrderConditionType.PRICE])
        try:
            preview = call_with_rate_limit_handling(
                self.client.preview_order, order, _label="conditional preview"
            )
        except ApiException as error:
            if is_trade_permission_error(error):
                self.skipTest(str(error))
            raise
        self.assertIsNotNone(preview)

    @pytest.mark.integ
    @pytest.mark.skipif(not COMPLEX_WRITES_ENABLED,
                        reason="conditional writes require TIGER_CONDITIONAL_WRITE_API=true")
    def test_create_query_modify_and_cancel_single_condition(self):
        self._require_qa_gateway()
        self._round_trip(self._creation_order([OrderConditionType.PRICE]), modify=True)

    @pytest.mark.integ
    @pytest.mark.skipif(not COMPLEX_WRITES_ENABLED,
                        reason="complex writes require TIGER_CONDITIONAL_WRITE_API=true")
    def test_create_query_and_cancel_multiple_conditions(self):
        self._require_qa_gateway()
        self._round_trip(self._creation_order([
            OrderConditionType.PRICE,
            OrderConditionType.ASK_PRICE,
            OrderConditionType.BID_PRICE,
        ]))

    @pytest.mark.integ
    @pytest.mark.skipif(not COMPLEX_WRITES_ENABLED,
                        reason="complex writes require TIGER_CONDITIONAL_WRITE_API=true")
    def test_create_query_and_cancel_attached_condition(self):
        self._require_qa_gateway()
        order = self._creation_order([OrderConditionType.PRICE], attached=True)
        self._round_trip(order)

    def _creation_order(self, price_types, attached=False):
        contract = stock_contract('AAPL', 'USD')
        if attached:
            order = limit_order_with_legs(
                self.config.account, contract, 'BUY', 1, LIMIT_PRICE,
                order_legs=[order_leg('PROFIT', price=999999, outside_rth=False)],
            )
        else:
            order = limit_order(self.config.account, contract, 'BUY', 1, LIMIT_PRICE)
        order.conditions = [
            {
                'id': index,
                'type': price_type.value,
                'value': INITIAL_TRIGGER_PRICE,
                'operator': 'GT',
                'conjunction': 'AND',
                'trading_session_type': 'RTH',
            }
            for index, price_type in enumerate(price_types, start=1)
        ]
        order.trigger_count = 1
        return order

    def _require_qa_gateway(self):
        gateway = os.getenv('TIGEROPEN_SERVER_URL', '')
        self.assertTrue(gateway and self.config.server_url == gateway,
                        "complex writes require an explicit QA Gateway")
        self.assertTrue(self.config._sandbox_debug, "complex writes require TEST credentials")
        self.assertTrue(self.config.account, "complex writes require a QA account")

    def _round_trip(self, order, modify=False):
        try:
            order_id = place_order_with_rate_limit_handling(self.client, order)
        except ApiException as error:
            if is_trade_permission_error(error):
                self.skipTest(str(error))
            raise
        child_ids = set(order.sub_ids or [])
        child_ids.update(
            item['id'] for item in (order.orders or [])
            if isinstance(item, dict) and item.get('id')
        )
        for child_id in child_ids - {order_id}:
            self.addCleanup(cancel_order_tolerating_terminal, self.client, child_id)
        self.assertTrue(order_id, "creation did not return a parent order ID")
        self.addCleanup(cancel_order_tolerating_terminal, self.client, order_id)

        self._assert_conditions(order_id, order.conditions)
        if not modify:
            return
        changed = [dict(condition, value=AMENDED_TRIGGER_PRICE) for condition in order.conditions]
        modification = limit_order(
            self.config.account, order.contract, 'BUY', order.quantity, LIMIT_PRICE
        )
        modification.id = order_id
        result = call_with_rate_limit_handling(
            self.client.modify_order, modification, conditions=changed,
            _label="modify_order", _skip_on_exhausted=False,
        )
        self.assertEqual(result, order_id)
        self._assert_conditions(order_id, changed)

    def _assert_conditions(self, order_id, expected):
        current = call_with_rate_limit_handling(
            self.client.get_order, id=order_id, _label="get_order", _skip_on_exhausted=False
        )
        self.assertIsNotNone(current)
        self.assertEqual(current.id, order_id)
        self.assertNotEqual(current.status, OrderStatus.EXPIRED)
        self.assertEqual(len(current.conditions or []), len(expected))
        for expected_condition, actual in zip(expected, current.conditions or []):
            for field, value in expected_condition.items():
                if field == 'value':
                    self.assertEqual(Decimal(actual[field]), Decimal(value))
                else:
                    self.assertEqual(actual.get(field), value)
        self.assertEqual(current.trigger_count, 1)
