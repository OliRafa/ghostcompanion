import logging
import sys
from functools import partial
from pathlib import Path
from typing import Callable

from ghostcompanion.configs.logging_config import configure_logging
from ghostcompanion.configs.settings import Settings
from ghostcompanion.core.provider.binance import BinanceProvider
from ghostcompanion.core.provider.blockchain import BlockchainProvider
from ghostcompanion.core.provider.coinbase import CoinbaseProvider
from ghostcompanion.core.provider.evm_wallet import EvmWalletProvider
from ghostcompanion.core.provider.interactive_brokers import InteractiveBrokersProvider
from ghostcompanion.core.provider.tastytrade import TastytradeProvider
from ghostcompanion.core.usecase.export_portfolio import ExportPortfolio
from ghostcompanion.core.usecase.import_cash_balance import ImportCashBalance
from ghostcompanion.core.usecase.import_crypto_transactions import (
    ImportCryptoTransactions,
)
from ghostcompanion.core.usecase.import_interactive_brokers_transactions import (
    ImportInteractiveBrokersTransactions,
)
from ghostcompanion.core.usecase.import_tastytrade_transactions import (
    ImportTastytradeTransactions,
)
from ghostcompanion.importer_runner import run_importers
from ghostcompanion.infra.binance.binance_api import BinanceApi
from ghostcompanion.infra.blockchain.mempool_space_api import MempoolSpaceApi
from ghostcompanion.infra.coinbase.coinbase_api import CoinbaseApi
from ghostcompanion.infra.defillama.defillama_api import DefiLlamaApi
from ghostcompanion.infra.dividends_provider.dividends_provider_adapter import (
    DividendsProviderAdapter,
)
from ghostcompanion.infra.dividends_provider.yahoo_finance_api import YahooFinanceApi
from ghostcompanion.infra.evm.aave_api import AaveApi
from ghostcompanion.infra.evm.alchemy_api import AlchemyApi
from ghostcompanion.infra.ghostfolio.ghostfolio_adapter import GhostfolioAdapter
from ghostcompanion.infra.ghostfolio.ghostfolio_api import GhostfolioApi
from ghostcompanion.infra.interactive_brokers.interactive_brokers_api import (
    InteractiveBrokersApi,
)
from ghostcompanion.infra.market_prices.market_price_adapter import MarketPriceAdapter
from ghostcompanion.infra.tastytrade.tastytrade_adapter import TastytradeAdapter
from ghostcompanion.infra.tastytrade.tastytrade_api import TastytradeApi
from ghostcompanion.repositories.binance_transaction_records import (
    BinanceTransactionRecords,
)
from ghostcompanion.repositories.config import ConfigRepository

logger = logging.getLogger(__name__)


def _should_run_binance_importer() -> bool:
    if Settings.Binance.API_KEY and Settings.Binance.SECRET:
        return True

    return False


def _should_run_coinbase_importer() -> bool:
    if Settings.Coinbase.API_KEY and Settings.Coinbase.SECRET:
        return True

    return False


def _should_run_tastytrade_importer() -> bool:
    if Settings.Tastytrade.CLIENT_SECRET and Settings.Tastytrade.REFRESH_TOKEN:
        return True

    return False


def _should_run_interactive_brokers_importer() -> bool:
    if Settings.InteractiveBrokers.QUERY and Settings.InteractiveBrokers.TOKEN:
        return True

    return False


def _import_crypto(
    ghostfolio: GhostfolioAdapter,
    config_repository: ConfigRepository,
    market_prices: MarketPriceAdapter,
    coinbase_provider: CoinbaseProvider | None,
    binance_provider: BinanceProvider | None,
) -> None:
    evm_wallet_provider = None
    if Settings.Evm.ALCHEMY_API_KEY:
        alchemy_api = AlchemyApi()
        evm_wallet_provider = EvmWalletProvider(
            alchemy_api, market_prices, AaveApi(alchemy_api)
        )
    import_crypto_transactions = ImportCryptoTransactions(
        BlockchainProvider(MempoolSpaceApi(), market_prices),
        coinbase_provider,
        config_repository,
        ghostfolio,
        evm_wallet_provider,
        binance_provider,
    )

    export_portfolio = ExportPortfolio(ghostfolio)
    for portfolio in import_crypto_transactions.execute():
        export_portfolio.execute(portfolio)


def _import_cash_balance(
    ghostfolio: GhostfolioAdapter,
    provider: CoinbaseProvider | BinanceProvider,
) -> None:
    logger.info(f"Starting {provider.ACCOUNT_NAME} cash balance import")
    ImportCashBalance(provider, ghostfolio).execute(provider.ACCOUNT_NAME)
    logger.info(f"{provider.ACCOUNT_NAME} cash balance import complete")


def _import_tastytrade(
    ghostfolio: GhostfolioAdapter, config_repository: ConfigRepository
) -> None:
    tastytrade_provider = TastytradeProvider(TastytradeAdapter(TastytradeApi()))
    import_tastytrade_transactions = ImportTastytradeTransactions(
        DividendsProviderAdapter(YahooFinanceApi()),
        ghostfolio,
        config_repository,
        tastytrade_provider,
    )
    ExportPortfolio(ghostfolio).execute(import_tastytrade_transactions.execute())

    logger.info("Starting Tastytrade cash balance import")
    ImportCashBalance(tastytrade_provider, ghostfolio).execute("Tastytrade")
    logger.info("Tastytrade cash balance import complete")


def _import_interactive_brokers(
    ghostfolio: GhostfolioAdapter, config_repository: ConfigRepository
) -> None:
    interactive_brokers = InteractiveBrokersProvider(InteractiveBrokersApi())
    import_interactive_brokers_transactions = ImportInteractiveBrokersTransactions(
        interactive_brokers, ghostfolio, config_repository
    )
    ExportPortfolio(ghostfolio).execute(
        import_interactive_brokers_transactions.execute()
    )

    logger.info("Starting Interactive Brokers cash balance import")
    ImportCashBalance(interactive_brokers, ghostfolio).execute("Interactive Brokers")
    logger.info("Interactive Brokers cash balance import complete")


if __name__ == "__main__":
    configure_logging(Settings.LOG_LEVEL)
    logger.info("Starting Ghostcompanion")

    ghostfolio = GhostfolioAdapter(GhostfolioApi())
    config_repository = ConfigRepository(Path(Settings.CONFIG_PATH))

    market_prices = MarketPriceAdapter(YahooFinanceApi(), DefiLlamaApi())
    coinbase_provider = (
        CoinbaseProvider(CoinbaseApi()) if _should_run_coinbase_importer() else None
    )
    binance_history_path = config_repository.get_binance_history_path()
    binance_provider = None
    if _should_run_binance_importer():
        binance_provider = BinanceProvider(
            BinanceApi(),
            market_prices,
            (
                BinanceTransactionRecords(binance_history_path).get_records()
                if binance_history_path
                else []
            ),
        )
    elif binance_history_path:
        logger.warning(
            "`binance.history_path` is set, but Binance is only imported with"
            " BINANCE_API_KEY and BINANCE_SECRET"
        )

    importers: dict[str, Callable[[], None]] = {}
    if coinbase_provider or binance_provider or config_repository.get_wallets():
        importers["Crypto"] = partial(
            _import_crypto,
            ghostfolio,
            config_repository,
            market_prices,
            coinbase_provider,
            binance_provider,
        )

    if coinbase_provider:
        importers["Coinbase cash balance"] = partial(
            _import_cash_balance, ghostfolio, coinbase_provider
        )

    if binance_provider:
        importers["Binance cash balance"] = partial(
            _import_cash_balance, ghostfolio, binance_provider
        )

    if _should_run_tastytrade_importer():
        importers["Tastytrade"] = partial(
            _import_tastytrade, ghostfolio, config_repository
        )

    if _should_run_interactive_brokers_importer():
        importers["Interactive Brokers"] = partial(
            _import_interactive_brokers, ghostfolio, config_repository
        )

    failed = run_importers(importers)
    if failed:
        logger.error(f"Finished with failed imports: {', '.join(failed)}")
        sys.exit(1)

    logger.info("Done!")
