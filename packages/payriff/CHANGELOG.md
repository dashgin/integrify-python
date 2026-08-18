# Changelog

All notable changes to `integrify-payriff` are documented here. The format is
based on [Keep a Changelog](https://keepachangelog.com/) and this project follows
[Semantic Versioning](https://semver.org/).

## [0.1.0] - Unreleased

### Added

- Initial release: `create_order`, `get_order_information`, `refund` (`/api/v3/orders`,
  `/api/v3/orders/{order_id}`, `/api/v3/refund`).

### Known limitations

- `PRE_AUTH` / capture (`/api/v3/complete`) and `autoPay` (charging a saved card) are
  not implemented yet — no consumer needed them at write time.
- No webhook signature verification: Payriff's docs do not document one. Consumers
  must treat `callbackUrl` deliveries as an unauthenticated trigger and confirm the
  real status via `get_order_information()`, never trust the callback body directly.
- `Currency` is intentionally untyped (`str`) rather than an enum — the official
  enum-reference page (`beta-docs.payriff.com/enum-reference`) did not resolve at
  write time, so the known value set could be incomplete.

[0.1.0]: https://github.com/Integrify-SDK/integrify-python/releases/tag/payriff-0.1.0
