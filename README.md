# qiff

Cumulative trading bot for Binance.

> **Status: deprecated.** This project is no longer maintained and has been superseded by a newer version. It is published for reference only.

> **Risk disclaimer.** This software places real orders with real money when run in live mode. It comes with no warranty and is not financial advice. Use it at your own risk.

## What it does

qiff watches the highest-ranked Binance markets over websocket kline streams, predicts entries with random forest models trained on historical data, and manages each trade through base and settlement (OCO) orders.

- **Live app** (`app.py`): an exploration process re-ranks top markets periodically. One sniffer process per market consumes the shared websocket stream, computes TA-Lib features, queries the models, and walks each trade through its stages (forecasting, predicted, verified, initiated, tracing, finished). Shared state is passed between processes through a `multiprocessing` Manager namespace.
- **Data mining** (`datamining/`): collect tickers and klines, label trade points and build features, then train the models used by the live app.
- **Utilities** (`utilities/`, `cronjobs.py`): exchange info refresh, market age deny/allow lists, log cleanup, and trade volume reports.

Strategy parameters are plain Python constants under `config/`.

## Setup

Requires Python 3.8 or 3.9 (dependencies are pinned to 2022 versions) and the native [TA-Lib](https://ta-lib.org/) C library.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

Credentials are read from a `.env` file in the repo root, which is not included. The variables the code reads are:

- `BINANCE_API_ENDPOINT`, `BINANCE_API`, `BINANCE_SAPI`, `BINANCE_WSS_ENDPOINT`, `BINANCE_PUBLIC_KEY`, `BINANCE_SECRET_KEY`
- `KUCOIN_API_ENDPOINT`, `KUCOIN_API`, `KUCOIN_PUBLIC_KEY`, `KUCOIN_SECRET_KEY`
- `TELEGRAM_API_ENDPOINT`, `TELEGRAM_PARSE_MODE`, `TELEGRAM_{NTF,CFT,PDT}_CHAT_ID`, `TELEGRAM_{NTF,CFT,PDT}_BOT_TOKEN`
- `APP_VERSION`

The trained models are not included. Train your own with the data mining scripts and point `config/strategy/cft/models.py` at them.

## Usage

Run everything from the repository root, since paths are relative.

```sh
python3 app.py -m   # mock mode: simulated trading and wallet
python3 app.py      # live mode: places real orders
python3 cronjobs.py # daily exchange info and list refresh
```

Data mining, in order (each script supports `-h`):

```sh
python3 datamining/collect/tickers_and_klines.py
python3 datamining/digest/tradepoints.py
python3 datamining/digest/features.py
python3 datamining/digest/merge.py
python3 datamining/modeling/rfc_model.py
```

## License

[MIT](LICENSE)

## Authors

- [@tipsygoo](https://www.github.com/tipsygoo)
