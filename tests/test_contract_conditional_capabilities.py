import json
import unittest

from tigeropen.trade.domain.contract import Contract
from tigeropen.trade.response.contracts_response import ContractsResponse


class ContractConditionalCapabilitiesTest(unittest.TestCase):
    def parse(self, data):
        response = ContractsResponse()
        response.parse_response_content({'code': 0, 'message': 'success', 'data': data})
        return response.contracts

    def test_single_and_batch_preserve_contract_id_and_capabilities(self):
        item = {
            'contractId': 2030,
            'symbol': 'AAPL',
            'secType': 'STK',
            'conditionalOrderSupported': True,
            'availableConditionalOrderTypes': ['LMT', 'MKT']
        }
        for data in (item, {'items': [item]}, [item], json.dumps(item)):
            contract = self.parse(data)[0]
            self.assertEqual(2030, contract.contract_id)
            self.assertIs(True, contract.conditional_order_supported)
            self.assertEqual(['LMT', 'MKT'], contract.available_conditional_order_types)

    def test_false_and_empty_list_are_not_missing(self):
        contract = self.parse({
            'contractId': 2030,
            'symbol': 'AAPL',
            'conditionalOrderSupported': False,
            'availableConditionalOrderTypes': []
        })[0]
        self.assertIs(False, contract.conditional_order_supported)
        self.assertEqual([], contract.available_conditional_order_types)
        self.assertIs(False, contract.to_dict()['conditional_order_supported'])

    def test_legacy_missing_or_null_capabilities_remain_none(self):
        for data in (
            {'contractId': 2030, 'symbol': 'AAPL'},
            {
                'contractId': 2030,
                'symbol': 'AAPL',
                'conditionalOrderSupported': None,
                'availableConditionalOrderTypes': None
            }
        ):
            contract = self.parse(data)[0]
            self.assertEqual(2030, contract.contract_id)
            self.assertIsNone(contract.conditional_order_supported)
            self.assertIsNone(contract.available_conditional_order_types)
        self.assertIsNone(Contract().conditional_order_supported)
        self.assertIsNone(Contract().available_conditional_order_types)

    def test_constructor_preserves_explicit_false_and_empty_list(self):
        contract = Contract(
            contract_id=2030, conditional_order_supported=False,
            available_conditional_order_types=[]
        )
        self.assertEqual(2030, contract.contract_id)
        self.assertIs(False, contract.conditional_order_supported)
        self.assertEqual([], contract.available_conditional_order_types)

    def test_unknown_upstream_order_type_is_preserved(self):
        contract = self.parse({
            'symbol': 'AAPL',
            'conditionalOrderSupported': True,
            'availableConditionalOrderTypes': ['FUTURE_ORDER_TYPE']
        })[0]
        self.assertEqual(['FUTURE_ORDER_TYPE'], contract.available_conditional_order_types)


if __name__ == '__main__':
    unittest.main()
