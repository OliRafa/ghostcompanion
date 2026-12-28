# Changelog

All notable changes to this project will be documented in this file.

## [3.4.2](https://github.com/OliRafa/ghostcompanion/compare/v3.4.1...v3.4.2) (2026-12-28)


### Bug Fixes

* keep importing other brokers when one fails ([55e6815](https://github.com/OliRafa/ghostcompanion/commit/55e6815dab2d296cac29cb5d2655ced6f61726b9))

## [3.4.1](https://github.com/OliRafa/ghostcompanion/compare/v3.4.0...v3.4.1) (2026-11-03)


### Bug Fixes

* **ghostfolio:** rewrite activities whose comment changed ([066d5f5](https://github.com/OliRafa/ghostcompanion/commit/066d5f58dbadccd723d09ff182cf4c387d074e3a))

# [3.4.0](https://github.com/OliRafa/ghostcompanion/compare/v3.3.0...v3.4.0) (2026-11-03)


### Features

* **binance:** book Convert orders and dust conversions made after the exports ([eef0ce8](https://github.com/OliRafa/ghostcompanion/commit/eef0ce874c8848a14357a4815f63825e0b9bda3e))
* **coinbase:** import Advanced Trade fills ([8a72df3](https://github.com/OliRafa/ghostcompanion/commit/8a72df335b98cb6a53f4fbf6490e9892ab867526))

# [3.3.0](https://github.com/OliRafa/ghostcompanion/compare/v3.2.0...v3.3.0) (2026-10-30)


### Features

* **binance:** import Binance trades, transfers and cash balance ([5324eee](https://github.com/OliRafa/ghostcompanion/commit/5324eee0c96334ae1b2ee28b62898102935b42fd))

# [3.2.0](https://github.com/OliRafa/ghostcompanion/compare/v3.1.0...v3.2.0) (2026-10-26)


### Features

* **aave:** book what EVM wallets lend and borrow on Aave ([d046b55](https://github.com/OliRafa/ghostcompanion/commit/d046b55660b2d5f1cb35e5d720664c8e24827c57))

# [3.1.0](https://github.com/OliRafa/ghostcompanion/compare/v3.0.0...v3.1.0) (2026-10-19)


### Features

* **crypto:** book Ethereum and Base wallets, swaps included ([16866c3](https://github.com/OliRafa/ghostcompanion/commit/16866c307bf9a3604ff571ed42ec82dd49b1a290))

# [3.0.0](https://github.com/OliRafa/ghostcompanion/compare/v2.6.0...v3.0.0) (2026-10-07)


### Bug Fixes

* **deps:** install ibflex 1.1 from PyPI ([df747a5](https://github.com/OliRafa/ghostcompanion/commit/df747a5339078eb4aebbb5d05aa208912ca031bc))
* **ghostfolio:** read activity symbol from assetProfile ([df6d981](https://github.com/OliRafa/ghostcompanion/commit/df6d981fab7ca18824a26b2ad05fc7fbcbef5a5a))


* feat(crypto)!: track self-custody wallets and transfers to them ([7f2da23](https://github.com/OliRafa/ghostcompanion/commit/7f2da239383483333d151c7a0778037ed4f58fe6))


### BREAKING CHANGES

* `symbol_mapping.yaml` is no longer read. Move its entries
under the `symbol_mapping` key of `ghostcompanion.yaml`; GhostCompanion
refuses to start while only the old file is present.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

# [2.6.0](https://github.com/OliRafa/ghostcompanion/compare/v2.5.1...v2.6.0) (2026-07-02)


### Features

* **tastytrade:** handle reverse splits alongside forward splits ([3423bbd](https://github.com/OliRafa/ghostcompanion/commit/3423bbdef6c2894e332ba554b0b08cc1fe9d8f01))

## [2.5.1](https://github.com/OliRafa/ghostcompanion/compare/v2.5.0...v2.5.1) (2026-05-30)


### Bug Fixes

* **ghostfolio:** use /activities endpoint after v3 dropped /order alias ([929452b](https://github.com/OliRafa/ghostcompanion/commit/929452b16a4628f95b7293df14322f94041308a8))

# [2.5.0](https://github.com/OliRafa/ghostcompanion/compare/v2.4.0...v2.5.0) (2026-03-19)


### Features

* **coinbase-cash-balance:** implement cash balance import for Coinbase ([63a6424](https://github.com/OliRafa/ghostcompanion/commit/63a6424f5ee1ef071ce0c64eebbdb8ff2b2d9cc1))

# [2.4.0](https://github.com/OliRafa/ghostcompanion/compare/v2.3.0...v2.4.0) (2026-03-19)


### Features

* **ibkr-cash-balance:** implement cash balance import for Interactive Brokers ([2493cd5](https://github.com/OliRafa/ghostcompanion/commit/2493cd5b8e8f3b6c484352abbd1b3a3a11bee111))

# [2.3.0](https://github.com/OliRafa/ghostcompanion/compare/v2.2.0...v2.3.0) (2026-03-18)


### Features

* **logging:** replace print statements with proper logging infrastructure ([2d290e5](https://github.com/OliRafa/ghostcompanion/commit/2d290e5f4770110fc0382b8d66e88fbaa5bc62d0))

# [2.2.0](https://github.com/OliRafa/ghostcompanion/compare/v2.1.0...v2.2.0) (2026-03-18)


### Features

* **cash-balance:** implement current cash balance import from Tastytrade ([b331c60](https://github.com/OliRafa/ghostcompanion/commit/b331c60cc296c36000c48c30bc9b50956cebec98)), closes [#19](https://github.com/OliRafa/ghostcompanion/issues/19)
* **logging:** replace print statements with proper logging infrastructure ([2d290e5](https://github.com/OliRafa/ghostcompanion/commit/2d290e5f4770110fc0382b8d66e88fbaa5bc62d0))

# [2.1.0](https://github.com/OliRafa/ghostcompanion/compare/v2.0.1...v2.1.0) (2025-12-30)


### Bug Fixes

* duplicating orders because of different fee values ([90e6072](https://github.com/OliRafa/ghostcompanion/commit/90e6072204b2be72eaa11e000217abf816e4010c))
* **ghostfolio:** ibkr duplicated trades insert ([7a59816](https://github.com/OliRafa/ghostcompanion/commit/7a59816ceba532abba9ffaaad33cb62dd2aa18d5))
* **interactive-brokers:** cancel trades not being correctly filtered ([4d6b9d9](https://github.com/OliRafa/ghostcompanion/commit/4d6b9d93ecd8e6670f48a7a71cff54ddbcf4898c))
* **interactive-brokers:** not importing ibkr trades when ghostfolio has older trades than what flexqueries gives ([55290f8](https://github.com/OliRafa/ghostcompanion/commit/55290f8d2535814654e623e70164f524e3201466))
* **settings:** reading new lines in coinbase secret as \\n ([fe7e21e](https://github.com/OliRafa/ghostcompanion/commit/fe7e21e097d708a954c7b38bf033586f2972778a))


### Features

* **interactive-brokers:** add dividends ([70d605a](https://github.com/OliRafa/ghostcompanion/commit/70d605ac1ead86a2c3ef794145ed0d94fbfff27a))
* **interactive-brokers:** add trades importer ([f6c86c7](https://github.com/OliRafa/ghostcompanion/commit/f6c86c71c2b2b6b5cfed962f156eebd6976b9e8e))

## [2.0.1](https://github.com/OliRafa/ghostcompanion/compare/v2.0.0...v2.0.1) (2025-12-09)


### Bug Fixes

* **account:** managed message stating old library name ([f746d56](https://github.com/OliRafa/ghostcompanion/commit/f746d566aade46534e90752c2c8809eed818fb11))
* **tastytrade:** not being able to login due to login method deprecation ([f695e79](https://github.com/OliRafa/ghostcompanion/commit/f695e790140d764fdd6402d118d0730175910c13))

# [2.0.0](https://github.com/OliRafa/ghostcompanion/compare/v1.5.2...v2.0.0) (2025-08-04)


### Code Refactoring

* rename project to ghostcompanion ([51f139a](https://github.com/OliRafa/ghostcompanion/commit/51f139aaa756e9f6234c88ba267a9c2649e23740))


### BREAKING CHANGES

* close #15.

## [1.5.2](https://github.com/OliRafa/tastytrade-ghostfolio/compare/v1.5.1...v1.5.2) (2025-05-09)


### Bug Fixes

* **readme:** change buy me a coffee url ([42132c4](https://github.com/OliRafa/tastytrade-ghostfolio/commit/42132c496e9cdecfe2eb9dee73bcb30c08754fe8))

## [1.5.1](https://github.com/OliRafa/tastytrade-ghostfolio/compare/v1.5.0...v1.5.1) (2025-05-08)


### Bug Fixes

* fix yfinance rate limit / too many requests ([e395b62](https://github.com/OliRafa/tastytrade-ghostfolio/commit/e395b62046592c185c90669efae03834d1f06469))

# [1.5.0](https://github.com/OliRafa/tastytrade-ghostfolio/compare/v1.4.3...v1.5.0) (2025-01-28)


### Features

* **dividends:** add dividends and dividend reinvestments calculations ([113789a](https://github.com/OliRafa/tastytrade-ghostfolio/commit/113789aa7208e2372fa7e659c1d5305cc5ecfdb7))

## [1.4.3](https://github.com/OliRafa/tastytrade-ghostfolio/compare/v1.4.2...v1.4.3) (2025-01-16)


### Bug Fixes

* fix tastytrade changing their api ([2be150e](https://github.com/OliRafa/tastytrade-ghostfolio/commit/2be150edee7487364008e7046721bbd6a1eb42a9))

## [1.4.2](https://github.com/OliRafa/tastytrade-ghostfolio/compare/v1.4.1...v1.4.2) (2024-12-23)


### Bug Fixes

* **forward-split:** fix unit price after split not being calculated properly ([6d59c38](https://github.com/OliRafa/tastytrade-ghostfolio/commit/6d59c38931ca77c0732f5e448420838196433567))

## [1.4.1](https://github.com/OliRafa/tastytrade-ghostfolio/compare/v1.4.0...v1.4.1) (2024-12-23)


### Bug Fixes

* fix outdated orders not being handled properly ([9f39e84](https://github.com/OliRafa/tastytrade-ghostfolio/commit/9f39e846d2de6be625ad53895bb33cbb461d31d9))

# [1.4.0](https://github.com/OliRafa/tastytrade-ghostfolio/compare/v1.3.1...v1.4.0) (2024-12-23)


### Features

* handle forward share splits ([06e32d6](https://github.com/OliRafa/tastytrade-ghostfolio/commit/06e32d617744c471600026319e45767b3fa04efd)), closes [#11](https://github.com/OliRafa/tastytrade-ghostfolio/issues/11)

## [1.3.1](https://github.com/OliRafa/tastytrade-ghostfolio/compare/v1.3.0...v1.3.1) (2024-12-23)


### Bug Fixes

* fix reinserting sell orders multiple times ([3fdda8c](https://github.com/OliRafa/tastytrade-ghostfolio/commit/3fdda8c799f4aa8b71a0659372c727e4a6b1d576))

# [1.3.0](https://github.com/OliRafa/tastytrade-ghostfolio/compare/v1.2.0...v1.3.0) (2024-12-20)


### Features

* automatically adapt symbol changes ([5f32ab4](https://github.com/OliRafa/tastytrade-ghostfolio/commit/5f32ab46561b05048e7076748366507ddff326f5))

# [1.2.0](https://github.com/OliRafa/tastytrade-ghostfolio/compare/v1.1.0...v1.2.0) (2024-12-20)


### Features

* **ghostfolio-export:** adapt symbols from mapping file for ghostfolio/yahoo ([5a2c82b](https://github.com/OliRafa/tastytrade-ghostfolio/commit/5a2c82bf97cd6f2e95b7d51b7c545c84863b3aca))

# [1.1.0](https://github.com/OliRafa/tastytrade-ghostfolio/compare/v1.0.0...v1.1.0) (2024-12-19)


### Features

* **trade-types:** add support for sell ([b578239](https://github.com/OliRafa/tastytrade-ghostfolio/commit/b578239ddf5009f4c72cdc7c735d2ca627d88c0f))

# 1.0.0 (2024-03-24)


### Bug Fixes

* fix activities not being added to the correct account id ([ecd956b](https://github.com/OliRafa/tastytrade-ghostfolio/commit/ecd956b1d2a8efa5c989a45ba636bbc793879ca1))


### Features

* **accounts:** add behaviour to get or create the account in ghostfolio ([51a04c7](https://github.com/OliRafa/tastytrade-ghostfolio/commit/51a04c75cba12ba665a436b4ae3fe6377262da20)), closes [#3](https://github.com/OliRafa/tastytrade-ghostfolio/issues/3)
* add filter for already inserted activities ([460884d](https://github.com/OliRafa/tastytrade-ghostfolio/commit/460884d37fbe9037b3437a2822a9af7c41b84bf0)), closes [#4](https://github.com/OliRafa/tastytrade-ghostfolio/issues/4)
* add ghostfolio activities pushing mechanism ([35c6b64](https://github.com/OliRafa/tastytrade-ghostfolio/commit/35c6b64151c2db68f595ab356eecd2092fd85110)), closes [#2](https://github.com/OliRafa/tastytrade-ghostfolio/issues/2)
* **tastytrade:** add behaviour to import buy transactions ([3406aa5](https://github.com/OliRafa/tastytrade-ghostfolio/commit/3406aa5f1ab5d193846b6472a908a2ffc0ae107c)), closes [#1](https://github.com/OliRafa/tastytrade-ghostfolio/issues/1)
