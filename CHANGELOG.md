# Changelog

All notable changes to this project will be documented in this file.
The format is based on [Keep a Changelog][docs-changelog], and the version adheres to [Semantic Versioning][docs-semver].


## Unreleased
### Added
- Auth dataclass model.
- Auth argument to InstanceClient methods.

## [2.1.1][changes-2.1.1] - 2026-12-18
### Fixed
- Password pruning in both LocalExecutor and PebbleExecutor classes.

## [2.1.0][changes-2.1.0] - 2026-12-16
### Fixed
- Update README to allow running integration tests in Ubuntu 26.04+.
### Added
- Auth plugin attribute considered within Instance client class.
- Auth plugin attribute to `User` model class.

## [2.0.1][changes-2.0.1] - 2026-10-15
### Fixed
- Extend cluster status list to include `INVALIDATED`.

## [2.0.0][changes-2.0.0] - 2026-09-16
### Fixed
- Safeguard instance client `delete_instance_users` method.
- Rename cluster client methods.
- Widen cluster client `options` argument type.
- Allow client classes instantiation without providing quoters.

## [1.1.1][changes-1.1.1] - 2026-08-18
### Fixed
- Allow control chars for JSONDecoder for cluster status output.

## [1.1.0][changes-1.1.0] - 2026-06-08
### Added
- Update router config to ClusterClient class.

## [1.0.0][changes-1.0.0] - 2026-05-26
### Added
- Timeout argument to BaseExecutor classes.
- Namespace package `mysql_shell_contrib`.
### Fixed
- Rename quoter and client classes.
- Reduce logging level when failing to get cluster labels.

## [0.9.0][changes-0.9.0] - 2026-04-13
### Added
- Build release all lock in BaseLockingQueryBuilder and CharmLockingQueryBuilder classes.

## [0.8.1][changes-0.8.1] - 2026-03-30
### Added
- Standard error parsing to the LocalExecutor class.

## [0.8.0][changes-0.8.0] - 2026-03-23
### Fixed
- Make role creation using CharmAuthorizationQueryBuilder idempotent

## [0.7.1][changes-0.7.1] - 2026-02-12
### Fixed
- Search-members method within InstanceClient class.

## [0.7.0][changes-0.7.0] - 2026-02-11
### Added
- Unbounded cache decorator within StringQueryQuoter class.
- Instance roles update methods within AuthQueryBuilder classes.
- Database creation method within InstanceClient class.
- Methods to search, install, and uninstall components within InstanceClient class.

## [0.6.1][changes-0.6.1] - 2026-01-20
### Fixed
- Search-members method within InstanceClient class.

## [0.6.0][changes-0.6.0] - 2026-01-12
### Added
- Logging query builder class.
### Fixed
- Search-processes method within InstanceClient class.
- Stop-processes method within InstanceClient class.

## [0.5.1][changes-0.5.1] - 2025-12-18
### Fixed
- Instance-label fetching within InstanceClient class.

## [0.5.0][changes-0.5.0] - 2025-12-17
### Added
- Search replication members method to InstanceClient class.
- Ability to update user attrs by the InstanceClient class.
### Fixed
- Rename InstanceStatus to InstanceState.
- Crash when querying instance role and instance state.
- Avoid parsing stderr within LocalExecutor class.

## [0.4.2][changes-0.4.2] - 2025-12-15
### Fixed
- Mistaken output parsing in the LocalExecutor class.

## [0.4.1][changes-0.4.1] - 2025-12-12
### Fixed
- Crash when querying instance version.
- Crash when querying instance label.
- Crash when querying instance role and instance status.
- Crash when parsing errors in the LocalExecutor class.
- Instance-config check method of ClusterClient class.
- Instance-config setup method of ClusterClient class.

## [0.4.0][changes-0.4.0] - 2025-12-10
### Added
- Get cluster labels method to InstanceClient class.
### Fixed
- Possible password leak in LocalExecutor.

## [0.3.0][changes-0.3.0] - 2025-12-05
### Added
- Process search method to InstanceClient class
- Reload TLS method to InstanceClient class.
- Check work method to InstanceClient class.
- Model to represent cluster roles.
- Timeout to cluster / cluster-set status fetching.
### Fixed
- Invalid InstanceStatus enum value.

## [0.2.0][changes-0.2.0] - 2025-12-03
### Added
- Lock fetching method to LockQueryBuilder classes.
- Instance-promote method to ClusterClient class.
- Instance-rejoin method to ClusterClient class.
- Instance-check method to ClusterClient class.
- Cluster-set cluster status enum.
- Complete error message to the LocalExecutor raised exception
### Fixed
- Crash when querying instance role and instance status.
- Possible password leak in LocalExecutor traceback info.

## [0.1.0][changes-0.1.0] - 2025-12-01
### Added
- Initial functionality.
- Initial test suite.
- Initial documentation.


[changes-0.1.0]: https://github.com/canonical/mysql-shell-client/releases/tag/0.1.0
[changes-0.2.0]: https://github.com/canonical/mysql-shell-client/compare/0.1.0...0.2.0
[changes-0.3.0]: https://github.com/canonical/mysql-shell-client/compare/0.2.0...0.3.0
[changes-0.4.0]: https://github.com/canonical/mysql-shell-client/compare/0.3.0...0.4.0
[changes-0.4.1]: https://github.com/canonical/mysql-shell-client/compare/0.4.0...0.4.1
[changes-0.4.2]: https://github.com/canonical/mysql-shell-client/compare/0.4.1...0.4.2
[changes-0.5.0]: https://github.com/canonical/mysql-shell-client/compare/0.4.2...0.5.0
[changes-0.5.1]: https://github.com/canonical/mysql-shell-client/compare/0.5.0...0.5.1
[changes-0.6.0]: https://github.com/canonical/mysql-shell-client/compare/0.5.1...0.6.0
[changes-0.6.1]: https://github.com/canonical/mysql-shell-client/compare/0.6.0...0.6.1
[changes-0.7.0]: https://github.com/canonical/mysql-shell-client/compare/0.6.1...0.7.0
[changes-0.7.1]: https://github.com/canonical/mysql-shell-client/compare/0.7.0...0.7.1
[changes-0.8.0]: https://github.com/canonical/mysql-shell-client/compare/0.7.1...0.8.0
[changes-0.8.1]: https://github.com/canonical/mysql-shell-client/compare/0.8.0...0.8.1
[changes-0.9.0]: https://github.com/canonical/mysql-shell-client/compare/0.8.1...0.9.0
[changes-1.0.0]: https://github.com/canonical/mysql-shell-client/compare/0.9.0...1.0.0
[changes-1.1.0]: https://github.com/canonical/mysql-shell-client/compare/1.0.0...1.1.0
[changes-1.1.1]: https://github.com/canonical/mysql-shell-client/compare/1.1.0...1.1.1
[changes-2.0.0]: https://github.com/canonical/mysql-shell-client/compare/1.1.1...2.0.0
[changes-2.0.1]: https://github.com/canonical/mysql-shell-client/compare/2.0.0...2.0.1
[changes-2.1.0]: https://github.com/canonical/mysql-shell-client/compare/2.0.1...2.1.0
[changes-2.1.1]: https://github.com/canonical/mysql-shell-client/compare/2.1.0...2.1.1
[docs-changelog]: https://keepachangelog.com/en/1.0.0/
[docs-semver]: https://semver.org/spec/v2.0.0.html
