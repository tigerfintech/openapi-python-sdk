# -*- coding: utf-8 -*-
"""
Created on 2018/10/31

@author: gaoan
"""
from tigeropen.common.response import TigerResponse
from tigeropen.common.util.order_utils import get_order_status
from tigeropen.common.util.string_utils import camel_to_underline, camel_to_underline_obj
from tigeropen.trade.domain.contract import Contract, OrderContractLeg
from tigeropen.trade.domain.order import Order, AlgoParams, Charge
from tigeropen.trade.response import CONTRACT_FIELDS

ORDER_FIELD_MAPPINGS = {'totalQuantity': 'quantity', 'filledQuantity': 'filled',
                        'remark': 'reason',
                        'openTime': 'order_time', 'latestTime': 'trade_time',
                        'algoParameters': 'algo_params',
                        'filledQuantityScale': 'filled_scale', 'totalQuantityScale': 'quantity_scale',
                        }


class OrdersResponse(TigerResponse):
    def __init__(self, page_token=None):
        super(OrdersResponse, self).__init__()
        self.result = []
        self.next_page_token = None
        self._page_token = page_token
        self._is_success = None

    def parse_response_content(self, response_content, secret_key=None):
        response = super(OrdersResponse, self).parse_response_content(response_content)
        if 'is_success' in response:
            self._is_success = response['is_success']

        if self.data:
            if 'items' in self.data:
                for item in self.data['items']:
                    order = OrdersResponse.parse_order(item, secret_key)
                    if order:
                        self.result.append(order)
                self.next_page_token = self.data.get('nextPageToken')
            elif 'symbol' in self.data:
                order = OrdersResponse.parse_order(self.data, secret_key)
                if order:
                    self.result.append(order)

    @staticmethod
    def parse_order(item, secret_key=None):
        contract_fields = {}
        order_fields = {}
        for key, value in item.items():
            if value is None:
                continue
            tag = ORDER_FIELD_MAPPINGS[key] if key in ORDER_FIELD_MAPPINGS else camel_to_underline(key)
            if tag in CONTRACT_FIELDS:
                contract_fields[tag] = value
            else:
                order_fields[tag] = value

        contract_id = contract_fields.get('contract_id')
        symbol = contract_fields.get('symbol')
        currency = contract_fields.get('currency')
        sec_type = contract_fields.get('sec_type')
        exchange = contract_fields.get('exchange')
        origin_symbol = contract_fields.get('origin_symbol')
        local_symbol = contract_fields.get('local_symbol')
        expiry = contract_fields.get('expiry')
        strike = contract_fields.get('strike')
        put_call = contract_fields.get('right')
        multiplier = contract_fields.get('multiplier')
        identifier = contract_fields.get('identifier')
        market = contract_fields.get('market')
        contract = Contract(symbol, currency, contract_id=contract_id, sec_type=sec_type, exchange=exchange,
                            origin_symbol=origin_symbol, local_symbol=local_symbol, expiry=expiry,
                            strike=strike, put_call=put_call, multiplier=multiplier, identifier=identifier,
                            market=market)
        account = order_fields.get('account')
        action = order_fields.get('action')
        order_type = order_fields.get('order_type')
        quantity = order_fields.get('quantity')
        limit_price = order_fields.get('limit_price')
        aux_price = order_fields.get('aux_price')
        trail_stop_price = order_fields.get('trail_stop_price')
        trailing_percent = order_fields.get('trailing_percent')
        percent_offset = order_fields.get('percent_offset')
        time_in_force = order_fields.get('time_in_force')
        expire_time = order_fields.get('expire_time')
        outside_rth = order_fields.get('outside_rth')
        filled = order_fields.get('filled')
        avg_fill_price = order_fields.get('avg_fill_price')
        commission = order_fields.get('commission')
        realized_pnl = order_fields.get('realized_pnl')
        id_ = order_fields.get('id')
        order_id = order_fields.get('order_id')
        parent_id = order_fields.get('parent_id')
        status = get_order_status(order_fields.get('status'))
        algo_params = AlgoParams.from_tags(order_fields.get('algo_params'))
        liquidation = order_fields.get('liquidation')
        algo_strategy = order_fields.get('algo_strategy')
        discount = order_fields.get('discount')
        attr_desc = order_fields.get('attr_desc')
        source = order_fields.get('source')
        user_mark = order_fields.get('user_mark')
        can_modify = order_fields.get('can_modify')
        external_id = order_fields.get('external_id')
        is_open = order_fields.get('is_open')
        combo_type = order_fields.get('combo_type')
        combo_type_desc = order_fields.get('combo_type_desc')
        filled_scale = order_fields.get('filled_scale')
        quantity_scale = order_fields.get('quantity_scale')
        total_cash_amount = order_fields.get('total_cash_amount')
        filled_cash_amount = order_fields.get('filled_cash_amount')
        refund_cash_amount = order_fields.get('refund_cash_amount')
        attr_list = order_fields.get('attr_list')
        gst = order_fields.get('gst')
        trading_session_type = order_fields.get('trading_session_type')
        display_size = order_fields.get('display_size')
        min_display_size = order_fields.get('min_display_size')
        check_intervals = order_fields.get('check_intervals')
        price_type = order_fields.get('price_type')
        start_time = order_fields.get('start_time')
        end_time = order_fields.get('end_time')

        order = Order(account, contract, action, order_type, quantity, limit_price=limit_price, aux_price=aux_price,
                      trail_stop_price=trail_stop_price, trailing_percent=trailing_percent,
                      percent_offset=percent_offset, time_in_force=time_in_force, outside_rth=outside_rth,
                      filled=filled, avg_fill_price=avg_fill_price, commission=commission,
                      realized_pnl=realized_pnl, id=id_, order_id=order_id, parent_id=parent_id,
                      algo_params=algo_params, liquidation=liquidation, algo_strategy=algo_strategy, discount=discount,
                      attr_desc=attr_desc, source=source, user_mark=user_mark, expire_time=expire_time,
                      can_modify=can_modify, external_id=external_id, is_open=is_open, combo_type=combo_type,
                      combo_type_desc=combo_type_desc, filled_scale=filled_scale, quantity_scale=quantity_scale,
                      total_cash_amount=total_cash_amount,
                      filled_cash_amount=filled_cash_amount, refund_cash_amount=refund_cash_amount, attr_list=attr_list,
                      gst=gst, trading_session_type=trading_session_type,
                      display_size=display_size, min_display_size=min_display_size, check_intervals=check_intervals,
                      price_type=price_type, start_time=start_time, end_time=end_time)
        if 'order_time' in order_fields:
            order.order_time = order_fields.get('order_time')
        if 'trade_time' in order_fields:
            order.trade_time = order_fields.get('trade_time')
        if 'latest_price' in order_fields:
            order.latest_price = order_fields.get('latest_price')
        if 'update_time' in order_fields:
            order.update_time = order_fields.get('update_time')
        if 'reason' in order_fields:
            order.reason = order_fields.get('reason')
        if secret_key is not None:
            order.secret_key = secret_key
        order.status = status
        if 'legs' in order_fields:
            order.contract_legs = [OrderContractLeg(**camel_to_underline_obj(leg)) for leg in order_fields['legs']]
        if 'charges' in order_fields:
            order.charges = [Charge(**camel_to_underline_obj(charge)) for charge in order_fields['charges']]
        if 'conditions' in order_fields:
            order.conditions = camel_to_underline_obj(order_fields['conditions'])
        if 'trigger_count' in order_fields:
            order.trigger_count = order_fields.get('trigger_count')
        return order

    def __str__(self):
        return f'<{self.__class__.__name__}: result: {self.result}, next_page_token: {self.next_page_token}>'
