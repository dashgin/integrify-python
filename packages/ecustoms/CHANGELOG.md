# Changelog

All notable changes to `integrify-ecustoms` are documented here. The format
is based on [Keep a Changelog](https://keepachangelog.com/) and this project
follows [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-08-17

### Added

- Initial release — full coverage of the State Customs Committee `Carriers V4` API
  (declare / commercial / Azerpost declarations, edits, deletions, add-to-box, depesh,
  search + approve flows, airwaybill lookups and the goods-group catalogue).
- Sync (`ECustomsClient`) and async (`ECustomsAsyncClient`) clients with full type hints
  and autocomplete via sync/async overloads.
- `ResponseCode` enum covering every documented DGK error code (these are not in the
  swagger file), with `ResponseCode.parse()` accepting both the numeric and the
  zero-padded string form, exposed as `.error_code` on `BaseResponseSchema` and
  `ExceptionSchema`.
- Request/response pydantic schemas with explicit aliases for the API's non-uniform
  field names (`trackinG_NO`, `idxaL_NAME`, `OperationDate`, ...).

[1.0.0]: https://github.com/Integrify-SDK/integrify-python/releases/tag/ecustoms-1.0.0
