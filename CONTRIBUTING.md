# Contributing

Contributions are welcome — bug reports, fixes, new metadata mappings, documentation,
and reuse examples. Please follow the [Code of Conduct](CODE_OF_CONDUCT.md) in all
project spaces.

## Setup

Requires [uv](https://docs.astral.sh/uv/) and Python ≥ 3.13:

```bash
git clone https://github.com/maehr/zenodo-cli-mcp.git
cd zenodo-cli-mcp
uv sync
```

For anything that talks to Zenodo, copy [`.env.example`](.env.example) to `.env` and
fill in your tokens. Test against <https://sandbox.zenodo.org/> (a separate account and
token) before touching production.

## Before opening a pull request

Run the full local check suite — CI runs the same steps and enforces 100% coverage:

```bash
uv run pytest            # tests + doctests, 100% coverage enforced
uv run ruff check .      # lint
uv run ruff format .     # format
uv run ty check          # type check
uv run prek run --all-files
```

## Pull request process

1. Open an issue first for behavior changes, new tooling, or larger features.
2. Keep pull requests focused and describe the user need they address.
3. Update affected docs together (`README.md`, `examples/`, `AGENTS.md`).
4. Commit with [Conventional Commits](https://www.conventionalcommits.org/) — use
   `uv run cz commit`. The changelog is generated with [git-cliff](https://git-cliff.org/).
5. Make sure the check suite above passes, then request review.

## Releasing

Only a maintainer runs these steps. Do not run them to try them out.

**Caution: a release to PyPI and to the MCP Registry is public and permanent. Check the version first.**

### Rehearse on TestPyPI

1. Start the `Release` workflow manually from `main`.
2. Install the wheel from its TestPyPI file URL, then check both commands.

   ```bash
   uvx --from "zenodo-cli-mcp @ <TestPyPI wheel URL>" zenodo --help
   uvx --from "zenodo-cli-mcp @ <TestPyPI wheel URL>" zenodo-mcp
   ```

A manual run builds a unique `.devN` version and cannot publish to PyPI.
Start a new run for each rehearsal. Do not re-run an old one.

### Publish

1. Set the version in `pyproject.toml`, `server.json` (two places), `.claude-plugin/plugin.json`, and `CITATION.cff`.
   Version `0.1.0` is already set. The tests check that all versions agree.
2. Update the lockfile and the changelog.

   ```bash
   uv lock
   uv run --locked git-cliff --tag vX.Y.Z --output CHANGELOG.md
   ```

3. Merge these changes to `main` through a pull request.
4. Create a signed tag on the merged commit, then push it. Do not use `cz bump`.

   ```bash
   git tag -s vX.Y.Z -m "vX.Y.Z"
   git push origin vX.Y.Z
   ```

5. Examine the build artifacts, then approve the `pypi` environment.
   The workflow publishes to PyPI, then to the MCP Registry.
6. Create the GitHub release from the tag with the changelog.

If the registry job fails because of a temporary error, retry only that job.
If `server.json` or the README contains an error, publish a new patch version.

The registry finds the `mcp-name` comment in the README on PyPI to verify ownership. Do not remove it.

## Reporting security issues

Please do **not** open a public issue for vulnerabilities. See [SECURITY.md](SECURITY.md).
