"""Run with a directory containing tiger_openapi_config.properties."""
import argparse

from tigeropen.quote.quote_client import QuoteClient
from tigeropen.quote.request.option_analytics import OptionExpiryAnalysisQuery, OptionGexQuery
from tigeropen.tiger_open_config import TigerOpenClientConfig


def main():
    parser = argparse.ArgumentParser(description='Query US option analytics')
    parser.add_argument('config_dir')
    args = parser.parse_args()
    quote_client = QuoteClient(TigerOpenClientConfig(props_path=args.config_dir))

    gex = quote_client.get_option_gex([OptionGexQuery('AAPL', include_expiry_dates=True)])
    print(gex)

    items = [OptionExpiryAnalysisQuery('AAPL', default_expiry_order=1, include_expiry_dates=True)]
    distribution = quote_client.get_option_volume_distribution(items)
    print(distribution)

    max_pain = quote_client.get_option_max_pain(items)
    print(max_pain)


if __name__ == '__main__':
    main()
