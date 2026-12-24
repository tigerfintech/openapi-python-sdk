# -*- coding: utf-8 -*-
"""
Created on 2018/9/20

@author: gaoan
"""
USER_TOKEN_REFRESH = "user_token_refresh"

# 订单
ORDER_NO = "order_no"
PREVIEW_ORDER = "preview_order"
PLACE_ORDER = "place_order"
CANCEL_ORDER = "cancel_order"
MODIFY_ORDER = "modify_order"

"""
账户/资产
"""
ACCOUNTS = "accounts"
ASSETS = "assets"
PRIME_ASSETS = "prime_assets"
POSITIONS = "positions"
ORDERS = "orders"
ACTIVE_ORDERS = "active_orders"  # 待成交订单
INACTIVE_ORDERS = "inactive_orders"  # 已撤销订单
FILLED_ORDERS = "filled_orders"  # 已成交订单
ORDER_TRANSACTIONS = "order_transactions"  # 订单成交记录
ANALYTICS_ASSET = "analytics_asset"
SEGMENT_FUND_HISTORY = "segment_fund_history"
SEGMENT_FUND_AVAILABLE = "segment_fund_available"
TRANSFER_SEGMENT_FUND = "transfer_segment_fund"
CANCEL_SEGMENT_FUND = "cancel_segment_fund"
PLACE_FOREX_ORDER = "place_forex_order"
ESTIMATE_TRADABLE_QUANTITY = "estimate_tradable_quantity"
TRANSFER_FUND = "transfer_fund"
AGGREGATE_ASSETS = "aggregate_assets"
FUND_DETAILS = "fund_details"
POSITION_TRANSFER = "position_transfer"  # 内部转股
POSITION_TRANSFER_RECORDS = "position_transfer_records"  # 内部转股记录
POSITION_TRANSFER_DETAIL = "position_transfer_detail"  # 内部转股详情
POSITION_TRANSFER_EXTERNAL_RECORDS = "position_transfer_external_records"  # 外部转股记录

# 期权行权
OPTION_EXERCISE_SUBMIT = "option_exercise_submit"  # 提交行权/作废申请
OPTION_EXERCISE_CHECK = "option_exercise_check"  # 行权检验（预估结果）
OPTION_EXERCISE_PAGE = "option_exercise_record"  # 分页查询行权记录
OPTION_EXERCISE_POSITION = "option_exercise_position"  # 查询可行权持仓
OPTION_EXERCISE_CANCEL = "option_exercise_cancel"  # 撤销行权申请

USER_LICENSE = "user_license"

"""
合约
"""
CONTRACT = "contract"
CONTRACTS = "contracts"
QUOTE_CONTRACT = "quote_contract"

"""
行情
"""
MARKET_STATE = "market_state"
ALL_SYMBOLS = "all_symbols"
ALL_SYMBOL_NAMES = "all_symbol_names"
BRIEF = "brief"
STOCK_DETAIL = "stock_detail"
TIMELINE = "timeline"
HISTORY_TIMELINE = "history_timeline"
KLINE = "kline"
TRADE_TICK = "trade_tick"
QUOTE_REAL_TIME = "quote_real_time"
QUOTE_DELAY = "quote_delay"
QUOTE_SHORTABLE_STOCKS = "quote_shortable_stocks"
QUOTE_STOCK_TRADE = "quote_stock_trade"
QUOTE_DEPTH = "quote_depth"  # level2 深度行情
GRAB_QUOTE_PERMISSION = "grab_quote_permission"  # 抢占行情
MARKET_SCANNER = "market_scanner"  # 选股器
MARKET_SCANNER_TAGS = "market_scanner_tags"
GET_QUOTE_PERMISSION = "get_quote_permission"
ADDON_ENTITLEMENTS = "addon_entitlements"  # 附加套餐权益查询
TRADING_CALENDAR = "trading_calendar"
STOCK_BROKER = "stock_broker"  # 港股股票实时经纪队列
BROKER_HOLD = "broker_hold"
CAPITAL_DISTRIBUTION = "capital_distribution"  # 股票当日资金分布
CAPITAL_FLOW = "capital_flow"  # 股票资金流向
WARRANT_FILTER = "warrant_filter"
WARRANT_REAL_TIME_QUOTE = "warrant_real_time_quote"
KLINE_QUOTA = "kline_quota"  # 历史k线额度
STOCK_FUNDAMENTAL = "stock_fundamental"
TRADE_RANK = "trade_rank"
QUOTE_OVERNIGHT = "quote_overnight"

# 期权行情
OPTION_EXPIRATION = "option_expiration"
OPTION_CHAIN = "option_chain"
OPTION_BRIEF = "option_brief"
OPTION_KLINE = "option_kline"
OPTION_TRADE_TICK = "option_trade_tick"
OPTION_DEPTH = "option_depth"
ALL_HK_OPTION_SYMBOLS = "all_hk_option_symbols"
OPTION_TIMELINE = "option_timeline"
OPTION_ANALYSIS = "option_analysis"
OPTION_GEX = "option_gex"
OPTION_VOLUME_DISTRIBUTION = "option_volume_distribution"
OPTION_MAX_PAIN = "option_max_pain"


# 期货行情
FUTURE_EXCHANGE = "future_exchange"
FUTURE_CONTRACT_BY_CONTRACT_CODE = "future_contract_by_contract_code"
FUTURE_CONTRACT_BY_EXCHANGE_CODE = "future_contract_by_exchange_code"
FUTURE_CONTRACTS = "future_contracts"
FUTURE_CONTINUOUS_CONTRACTS = "future_continuous_contracts"
FUTURE_CURRENT_CONTRACT = "future_current_contract"
FUTURE_HISTORY_MAIN_CONTRACT = "future_history_main_contract"
FUTURE_KLINE = "future_kline"
FUTURE_REAL_TIME_QUOTE = "future_real_time_quote"
FUTURE_TICK = "future_tick"
FUTURE_TRADING_DATE = "future_trading_date"
FUTURE_DEPTH = "future_depth"

# 基金行情
FUND_ALL_SYMBOLS = "fund_all_symbols"
FUND_CONTRACTS = "fund_contracts"
FUND_QUOTE = "fund_quote"
FUND_HISTORY_QUOTE = "fund_history_quote"

# 公司行动, 财务数据
FINANCIAL_DAILY = 'financial_daily'
FINANCIAL_REPORT = 'financial_report'
CORPORATE_ACTION = 'corporate_action'
# 换汇
FINANCIAL_CURRENCY = "financial_currency"
FINANCIAL_EXCHANGE_RATE = "financial_exchange_rate"

# 行业数据
INDUSTRY_LIST = 'industry_list'
INDUSTRY_STOCKS = 'industry_stocks'
STOCK_INDUSTRY = 'stock_industry'

# 资讯
NEWS_STOCK_LIST = "news_stock_list"  # 个股新闻列表
NEWS_HIGHLIGHT_LIST = "news_highlight_list"  # 市场要闻列表

