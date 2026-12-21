# Release procedure

The owner approved public release and Apache-2.0 licensing for newly authored IVP on December 21, 2026. No automatic deployment, package-registry publishing, foundation admission or paid service is enabled.

1. Run `python -m unittest discover -s tests -v`, `python demo/run.py`, `python demo/mcp_client.py` and `python scripts/check_release.py` in the pinned environment. Compare the deterministic demo output to examples/demo-result.json.
2. Build wheel/sdist with `python -m build --no-isolation`. Inspect file inventories, LICENSE/NOTICE and package metadata. Install the wheel into a fresh environment; repeat CLI validation and all MCP tool smoke tests.
3. Review tracked files and reachable Git history for secrets, private-product code/data, unsafe artifacts and unsupported claims. Record hashes, test totals, dependency audit scope, operating cost and limitations.
4. Require successful public GitHub Actions Linux/Python checks on the release commit. CI runs on pushes/PRs and manual dispatch with read-only token permissions, no repository secrets, no deployment/publishing permissions, bounded time and short-lived artifacts. Pull-request code never receives release credentials. Use only free public runners.
5. A human steward reviews the candidate. Create an annotated experimental pre-release tag and GitHub release with built artifacts/checksums and explicit limitations; there is no PyPI upload. Do not assert a cryptographically signed release unless one was actually made. No credential change is needed for the release.

Keep the prior commits/tags and build artifacts. Fix forward or revert code if necessary; a public permissive-license grant and downloaded copies cannot reliably be recalled. Document corrections transparently. Breaking schema changes require a new protocol version. The Python package uses semantic pre-release versions.

AAIF application submission is separate from release. Complete required legal/signatory and human-maintainer evidence first. Voting, execution of LF agreements and technical onboarding occur through the official admission process, not a release workflow.
