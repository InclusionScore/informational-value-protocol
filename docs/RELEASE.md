# Release procedure

Preparation release0.1.0a1 is local/private. No package registry, public deployment or AAIF submission occurs automatically. The inactive workflow template documents a possible public CI configuration and consumes no remote CI minutes.

1. Run `python -m unittest discover -s tests -v`, `python demo/run.py`, `python demo/mcp_client.py`, `python scripts/check_release.py` in the pinned environment.
2. Run `python -m build --no-isolation`; inspect wheel/sdist inventories and licenses. Install the wheel into a fresh environment and repeat CLI/MCP smoke tests.
3. Record versions, test totals, dependency audit result, artifact hashes, limitations and unresolved legal gates. Review every tracked file and commit for private IP, secrets and unsupported claims.
4. Owner approves exact public commit, legal rights/Apache-2.0 activation, contact details and publication. Replace preparation LICENSE with approved text and confirm NOTICE/holder, then rerun all checks. A proposed license file is not an activated release.
5. Only after approval change repository visibility and publish a reviewed pre-release/tag. Do not auto-enable Actions or package publishing, run paid services or submit AAIF paperwork.

Revision/rollback: retain private commits/tags and build artifacts. Before public visibility, revert the candidate in Git if needed. After public licensing, copies and license grants cannot be reliably recalled; this is why the review/approval gate precedes release. Schema breaking changes get a new protocol version; package compatibility uses semantic pre-release versions.
