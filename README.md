# Invokrum Community

Public distribution and community contract surface for **Invokrum**, a deterministic prompt-overlay composition and attestation engine for governed AI contexts.

## Repository role

The private canonical `hackelia-micrantha/invokrum` repository owns current implementation, product build, and canonical release identity. This public repository owns the community-facing contract surface: historical release artifacts, package metadata, CLI/schema contracts, examples, manual pages, verification documentation, and contribution material that is intentionally public.

The repository began as an independently buildable public implementation snapshot. That history remains public historical disclosure and is not erased by the current migration.

New public executable binary releases are retired. Preserve existing source tags, historical artifacts and their verification records. The currently published source and source-building flake remain available; this repository continues to expose public contracts, schemas, examples and documentation. See [historical public binary distribution](docs/public-binary-distribution.md).

## Release metadata

Historical promoted binary releases use `release.json` with schema `invokrum.public-distribution/v1`, validated by [`schemas/invokrum-public-distribution-v1.schema.json`](schemas/invokrum-public-distribution-v1.schema.json).

The metadata binds the public package to one exact canonical repository/tag/commit and one explicit set of platform archive SHA-256 digests. Placeholder digests are not accepted.

## Design expectations

Public security claims and residual risks remain defined by the supported public contracts and the [threat model](docs/security/threat-model.md). In particular:

- public package evaluation/build must not require private repository state or credentials;
- historical artifact verification must retain canonical byte identity;
- release/package identity must remain tied to immutable hashes and canonical provenance;
- private implementation is attacker-cost/IP protection, not a security boundary;
- distributed binaries are assumed reverse engineerable;
- no secret, signing key, privileged credential, or authorization decision may depend on binary opacity;
- released schemas, CLI contracts, machine-readable formats, examples, and verification guidance remain inspectable publicly;
- security-sensitive reports use the private reporting path described in `SECURITY.md`.

## License

Invokrum Community is distributed under the Apache License 2.0. See [LICENSE](LICENSE).

The implementation already present in this repository was publicly available under Apache-2.0 before the source-exposure cutover. The distribution boundary does not retroactively alter that license or historical disclosure.

## Documentation maintenance

This project adopts the shared Micrantha documentation-sync process without copying its skill. The [project-specific maintenance contract](docs/documentation-maintenance.md) identifies public versus private authority, current source and historical release boundaries, validation entry points, and evidence required before making release or compatibility claims.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions to public contracts, packaging, examples, documentation, and other intentionally public surfaces are welcome. Implementation changes that belong to the private canonical engine require separate canonical review rather than silently establishing this repository as a second product build authority.
