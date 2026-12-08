# Historical public binary distribution

The planned public binary-only distribution cutover is retired. Existing historical assets, source tags, public source and contracts retain their existing terms. No new public executable binary releases are planned.

## Release metadata

A promoted release is described by `release.json` using `invokrum.public-distribution/v1` and the schema at `schemas/invokrum-public-distribution-v1.schema.json`.

The metadata binds one public distribution revision to:

- the canonical repository identity;
- the immutable canonical tag;
- the exact canonical commit;
- the explicitly supported binary target set;
- the archive name and SHA-256 digest for each target.

The v1 target set is intentionally bounded to targets for which canonical binaries are actually produced:

- `x86_64-unknown-linux-gnu`;
- `x86_64-apple-darwin`;
- `x86_64-pc-windows-msvc`.

Earlier source-build evaluation on aarch64 does not imply an aarch64 binary release. New binary targets require a reviewed contract change and real canonical artifacts.

## Nix contract

The current source-building Nix flake remains the published source installation path. Use exact reviewed source tags and locked inputs. The proposed public binary-only flake is no longer a delivery objective.

## Security boundary

Private implementation source is an intellectual-property and attacker-cost boundary, not an authorization or cryptographic boundary. Distributed executables are assumed reverse engineerable.

No secret, signing key, privileged credential, or authorization decision may rely on binary opacity. Checksums, signatures, SBOMs, and provenance are evidence about exact artifacts; they do not grant runtime or governance authority.

## Transition state

Previously published source and its license remain unchanged. Existing release metadata and hashes retain their historical verification role. No private source is exported by this change, and no new public binary distribution is authorized.
