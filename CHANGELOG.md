# Changelog
## [1.0.6] - 2026-06-03
### Added
- Optional OpenAI ecosystem plugin (extra dependency, non-mandatory)
  1. Lint error auto-fix via OpenAI LLM
  2. OpenAI prompt specification checker
  3. OpenAI project exclusive cache and log cleaner
- Add runnable example for OpenAI plugin usage
- Add .env template for OpenAI API configuration
### Improved
- Enhanced plugin expansion compatibility
- Minor comment polish across core modules
- Updated version metadata

## [1.0.5] - 2026-05-29
### Improved
- Unified logging format across all modules
- Enhanced file operation error handling
- Added boundary test cases for edge scenarios
- Improved runtime data save stability
- Cleaned up redundant blank lines for readability

### Fixed
- Minor warning handling in struct_cleaner

## [1.0.4] - 2026-05-28
### Added
- Added runtime state persistence (runtime.json)
- Added automatic cleanup history recording
- Extended cache directory detection
- Added more edge case test coverage

### Improved
- Enhanced logging format and error reporting
- Optimized file system traversal stability

## [1.0.3] - 2026-05-26
### Improved
- Enhanced logging with warning and error levels
- Added boundary test cases for auto-tester
- Improved exception handling for file operations

## [1.0.2] - 2026-05-24
### Added
- Added safe path verification
- Added structured logging system
- Added JSON export for benchmark results

## [1.0.1] - 2026-05-23
### Improved
- Improved path safety and protected system directories
- Added exception handling for file system operations