# Changelog

## [1.21.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.20.2...v1.21.0) (2026-12-21)

### Features

* **docs:** remove unnecessary uv run command examples ([ea13e1c](https://github.com/jonlabelle/imap-cleanup/commit/ea13e1c0a1fe9a58e53d0e9a7b199388e66ff664))

## [1.20.2](https://github.com/jonlabelle/imap-cleanup/compare/v1.20.1...v1.20.2) (2026-12-21)

### Dependencies

* **deps-uv:** update uv-build requirement from <0.14.0,>=0.12.0 to >=0.12.0,<0.15.0 ([#20](https://github.com/jonlabelle/imap-cleanup/issues/20)) ([ab7b9d5](https://github.com/jonlabelle/imap-cleanup/commit/ab7b9d5513aa363645641820d88a21d8562e1171))

## [1.20.1](https://github.com/jonlabelle/imap-cleanup/compare/v1.20.0...v1.20.1) (2026-12-21)

### Dependencies

* **deps-uv:** bump the uv-minor group across 1 directory with 2 updates ([#19](https://github.com/jonlabelle/imap-cleanup/issues/19)) ([95f175a](https://github.com/jonlabelle/imap-cleanup/commit/95f175a4161fa02674e92c0c53cab16b0385b95e))

# [1.20.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.19.0...v1.20.0) (2026-12-21)

### Features

* **delete:** add --skip-trash to delete and delete-folder ([#18](https://github.com/jonlabelle/imap-cleanup/issues/18)) ([59de4fc](https://github.com/jonlabelle/imap-cleanup/commit/59de4fcf18f80ff7b0e145bb5f2b7dd812b7c62a))

# [1.19.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.18.0...v1.19.0) (2026-12-21)

### Features

* **delete:** add --older-than option to delete messages by age in days ([#17](https://github.com/jonlabelle/imap-cleanup/issues/17)) ([fcba40a](https://github.com/jonlabelle/imap-cleanup/commit/fcba40a705afe20f6f2dafd9b83fb129f1b8eaf6))

# [1.18.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.17.0...v1.18.0) (2026-06-19)


### Features

* put all checksums in one artifact ([3d8969d](https://github.com/jonlabelle/imap-cleanup/commit/3d8969df97af4899b19b73d8d010d83d185943a7))

# [1.17.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.16.0...v1.17.0) (2026-06-19)


### Features

* include checksums in built artifacts ([2ab9286](https://github.com/jonlabelle/imap-cleanup/commit/2ab9286c73ab7cb55d4b34f1dd84b09ff65546c8))

# [1.16.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.15.0...v1.16.0) (2026-06-19)


### Features

* add version details for windows exec builds ([d5d3516](https://github.com/jonlabelle/imap-cleanup/commit/d5d351683055dba0ed4e066592e92991602a1b95))

# [1.15.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.14.0...v1.15.0) (2026-06-19)


### Features

* **ci:** add binary build process ([26bdb72](https://github.com/jonlabelle/imap-cleanup/commit/26bdb7251b13463fd32800a616f12a4ea07a31f0))

# [1.14.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.13.0...v1.14.0) (2026-06-19)


### Features

* enhance search criteria with size filters for deletion reports ([2724564](https://github.com/jonlabelle/imap-cleanup/commit/272456494196370c5e60edbf522d79473f04a233))

# [1.13.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.12.0...v1.13.0) (2026-06-15)


### Features

* add dry run configurations for deleting messages by UID with JSON output ([62d75e6](https://github.com/jonlabelle/imap-cleanup/commit/62d75e6bf3a4f1a5a33f9570363430c341375271))

# [1.12.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.11.0...v1.12.0) (2026-06-14)


### Features

* delete message(s) by UID ([449d8da](https://github.com/jonlabelle/imap-cleanup/commit/449d8daf6e903992043257fe9872383f542a95a4))

# [1.11.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.10.0...v1.11.0) (2026-06-13)


### Features

* refactor delete command, remove redundant preview option, add sample limit ([3b34c77](https://github.com/jonlabelle/imap-cleanup/commit/3b34c777fd9ddacd001d16afdb50b35d0e802cfb))

# [1.10.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.9.0...v1.10.0) (2026-06-13)


### Features

* add --preview and --preview-limit options to delete-folder command for message inspection ([10ce195](https://github.com/jonlabelle/imap-cleanup/commit/10ce1950f243e958d74b422441db526df4c142b7))

# [1.9.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.8.0...v1.9.0) (2026-06-12)


### Features

* bump minimum python version to 3.14 ([3ad9c87](https://github.com/jonlabelle/imap-cleanup/commit/3ad9c8715342c0c00fd1b3fe078ccfcc5fc492dd))

# [1.8.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.7.0...v1.8.0) (2026-06-12)


### Features

* bump minimum python version to 3.14 ([d349ba6](https://github.com/jonlabelle/imap-cleanup/commit/d349ba61436b543675a09936ffc40b73ca246015))

# [1.7.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.6.0...v1.7.0) (2026-06-09)


### Features

* add recursive delete-folder option with JSON output for dry run ([5892afb](https://github.com/jonlabelle/imap-cleanup/commit/5892afb8e221ed8c5f9d47f20f701003ac6f330f))

# [1.6.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.5.0...v1.6.0) (2026-06-09)


### Features

* enhance delete-folder command with size reporting methods and fallback logic ([5ce3224](https://github.com/jonlabelle/imap-cleanup/commit/5ce3224207b0160cba4c57ab1a1114bc589892a4))

# [1.5.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.4.0...v1.5.0) (2026-06-05)


### Features

* add recursive delete-folder option with dry run and execute capabilities ([7b12d19](https://github.com/jonlabelle/imap-cleanup/commit/7b12d1967126b3a63cc396cb28c51b04f107476d))

# [1.4.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.3.0...v1.4.0) (2026-06-05)


### Features

* add delete-folder command with dry run and execute options ([8108e1f](https://github.com/jonlabelle/imap-cleanup/commit/8108e1fc6271cce53a5d006ea74c9744b6b81d12))

# [1.3.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.2.0...v1.3.0) (2026-05-30)


### Features

* add message preview functionality to delete command ([9516848](https://github.com/jonlabelle/imap-cleanup/commit/95168487784df4261189389ae60f682633bad478))

# [1.2.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.1.0...v1.2.0) (2026-05-30)


### Features

* enhance folder reporting with size sorting and caveat warnings ([8ce5260](https://github.com/jonlabelle/imap-cleanup/commit/8ce526083888bd86550a6f971622d3dc6ee82e9b))

# [1.1.0](https://github.com/jonlabelle/imap-cleanup/compare/v1.0.0...v1.1.0) (2026-05-29)


### Features

* add IMAP cleanup actions ([#1](https://github.com/jonlabelle/imap-cleanup/issues/1)) ([bcf770c](https://github.com/jonlabelle/imap-cleanup/commit/bcf770c9c92bca2da71aad9423b0c0a66de2f56e))

# 1.0.0 (2026-05-29)


### Bug Fixes

* update semantic release workflow to use GitHub token directly ([2253ffe](https://github.com/jonlabelle/imap-cleanup/commit/2253ffee2d849f66ed8c1be4ad9830825fa54c3b))


### Features

* initial release of imap-cleanup with folder size reporting and quota support ([7164a9a](https://github.com/jonlabelle/imap-cleanup/commit/7164a9af0afd16102b630266713bd19c02415d21))
