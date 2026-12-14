# Public Health Scotland GitHub Workflows

<!-- badges: start -->
[![GitHub release (latest by
date)](https://img.shields.io/github/v/release/Public-Health-Scotland/actions)](https://github.com/Public-Health-Scotland/actions/releases/latest)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/Public-Health-Scotland/actions/badge)](https://scorecard.dev/viewer/?uri=github.com/Public-Health-Scotland/actions)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/10780/badge)](https://www.bestpractices.dev/projects/10780)
[![CodeQL](https://github.com/Public-Health-Scotland/actions/actions/workflows/github-code-scanning/codeql/badge.svg)](https://github.com/Public-Health-Scotland/actions/actions/workflows/github-code-scanning/codeql)
<!-- badges: end -->

## Description

This repository houses GitHub workflows for the Public Health Scotland (PHS) organisation. It centralises the management of workflows to ensure consistent Continuous Integration (CI) practices across PHS projects.

## Reusable workflows

Choose the workflow that matches the repository:

| Workflow | Intended use |
| --- | --- |
| [`phs_package_checks.yaml`](.github/workflows/phs_package_checks.yaml) | Public-facing R packages |
| [`phs_package_checks_internal.yaml`](.github/workflows/phs_package_checks_internal.yaml) | Internal R packages |
| [`phs_project_checks.yaml`](.github/workflows/phs_project_checks.yaml) | R projects that are not packages |

Add one of the following workflows under `.github/workflows/` in the
consuming repository, for example as `phs-checks.yaml`. Each example
uses v3.4.0 and shows the available configuration options. You can omit
`with` to use the workflow defaults. The other reusable workflows in
this repository are building blocks called by these three entry points.

The examples run on pull requests, pushes to `main` and manual runs.
If your default branch is `master`, change the push branch accordingly.

### Public-facing R packages

Runs the public package checks, including styling, documentation,
R CMD check, coverage and pkgdown where applicable. Extended checks
are skipped on draft pull requests. Linting is optional and runs on
pull requests only; pkgdown deployment runs after successful checks on
`main` or `master` on pushes and manual runs. R-hub checks are 
disabled by default but should be enabled to check compiled (C++)
code.

```yaml
name: PHS package checks

on:
  pull_request:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: write
  pull-requests: write
  statuses: write

jobs:
  checks:
    uses: Public-Health-Scotland/actions/.github/workflows/phs_package_checks.yaml@v3.4.0
    with:
      limit_parallel: false
      lint: true
      lint_changed_files_only: true
      lint_error_on_lint: false
      style: air
      rhub: false
      rhub_config: "gcc-asan, clang-ubsan, m1-san, valgrind, rchk"
    secrets:
      PHS_ACTIONS_TOKEN: ${{ secrets.PHS_ACTIONS_TOKEN }}
      CODECOV_TOKEN: ${{ secrets.CODECOV_TOKEN }}
```

### Internal R packages

Runs the internal package checks. Set `run_tests: true` to enable
unit tests and coverage; otherwise, these are disabled by default.
The example enables both. For packages with tests that cannot run in
GitHub Actions, omit `run_tests` or set it to `false`. Internal packages
also skip examples during R CMD check.

```yaml
name: PHS internal package checks

on:
  pull_request:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: write
  pull-requests: write
  statuses: write

jobs:
  checks:
    uses: Public-Health-Scotland/actions/.github/workflows/phs_package_checks_internal.yaml@v3.4.0
    with:
      limit_parallel: false
      run_tests: true
      lint: true
      lint_changed_files_only: true
      lint_error_on_lint: false
      style: air
    secrets:
      PHS_ACTIONS_TOKEN: ${{ secrets.PHS_ACTIONS_TOKEN }}
      CODECOV_TOKEN: ${{ secrets.CODECOV_TOKEN }}
```

### Non-package R projects

Checks R, R Markdown and Quarto syntax, checks the `renv.lock` file
when present, formats code and runs linting. Unlike the package
workflows, linting is always enabled. It checks changed files on pull
requests by default and all eligible files on pushes and manual runs.

```yaml
name: PHS project checks

on:
  pull_request:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: write
  pull-requests: write

jobs:
  checks:
    uses: Public-Health-Scotland/actions/.github/workflows/phs_project_checks.yaml@v3.4.0
    with:
      lint_changed_files_only: true
      lint_error_on_lint: false
      style: air
    secrets:
      PHS_ACTIONS_TOKEN: ${{ secrets.PHS_ACTIONS_TOKEN }}
```

The permissions above allow the workflows to write formatting and
documentation changes and, for packages, update commit statuses.
GitHub may restrict write permissions on pull requests from forks.

Both named secrets are optional inputs. `PHS_ACTIONS_TOKEN` can be
configured for automated commits when the default GitHub token is
insufficient. `CODECOV_TOKEN` is used for package coverage uploads;
configure it where Codecov requires authentication. An upload error
fails CI on pushes and manual runs, and on pull requests when the
Codecov token is supplied. Internal packages with `run_tests: false`
do not run the coverage workflow.

Omit secret mappings that are not needed. The caller must still grant
the workflow permissions shown above. GitHub does not normally pass
repository secrets to workflows triggered by pull requests from forks.

### Common options

| Input | Public package | Internal package | Project |
| --- | --- | --- | --- |
| `style` | `styler` | `styler` | `air` |
| `lint` | `false` | `false` | Always on |
| `lint_changed_files_only` | `true` | `true` | `true` |
| `lint_error_on_lint` | `false` | `false` | `false` |
| `limit_parallel` | `false` | `false` | Not applicable |
| `run_tests` | Not applicable | `false` | Not applicable |

The table shows the defaults in v3.4.0. The examples enable optional
linting and select Air for package formatting.

- `style`: choose `styler` or `air` for automatic R code formatting.
- `lint_changed_files_only`: set to `false` to lint all eligible files
  rather than only changed files on pull requests.
- `lint_error_on_lint`: set to `true` to fail the lint job when lint
  issues are found.
- `limit_parallel`: set to `true` to use shared concurrency groups for
  package-check jobs. This does not set a maximum parallelism for
  the R CMD check matrix.
- `run_tests`: enable unit tests and coverage for internal packages.

Pin a release or commit SHA appropriate for your repository. See the
linked workflow definitions for current inputs and permissions.

## Contributing

Guidelines for contributing to the repository. Contributions should be done entirely on GitHub. Follow these steps:

1. **Fork the Repository:** Click the "Fork" button at the top right of the repository page to create a copy of the repository in your GitHub account.
1. **Create a New Branch:** Navigate to your forked repository and click the "Branch" dropdown. Type a new branch name (e.g., feature-branch) and click "Create branch".
1. **Make Your Changes:** Use the GitHub web interface or clone the repository to your local machine to make your changes.
1. **Commit Your Changes:** If using the web interface, navigate to the file you modified, click the "Commit changes" button, and provide a commit message (e.g., Add some feature). If using a local clone, commit your changes and push them to your forked repository.
1. **Open a Pull Request:** Go to the original repository and click the "Pull requests" tab. Click the "New pull request" button, select your branch, and click "Create pull request". Provide a title and description for your pull request.
