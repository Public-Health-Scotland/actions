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
| `phs_package_checks.yaml` | Public-facing R packages |
| `phs_package_checks_internal.yaml` | Internal R packages |
| `phs_project_checks.yaml` | R projects that are not packages |

Add a workflow under `.github/workflows/` in the consuming repository.
For example:

```yaml
name: PHS checks

on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: write
  pull-requests: write
  statuses: write

jobs:
  checks:
    uses: Public-Health-Scotland/actions/.github/workflows/phs_package_checks.yaml@v3.3.0
    with:
      lint: true
      lint_changed_files_only: true
      lint_error_on_lint: false
      style: air
    secrets: inherit
```

For internal packages, use `phs_package_checks_internal.yaml` instead.
Set `run_tests: true` to enable the optional unit tests and coverage.
For non-package projects, use `phs_project_checks.yaml` and omit the
package-only `lint` input; project checks always include linting.

### Common options

| Input | Public package | Internal package | Project |
| --- | --- | --- | --- |
| `style` | `styler` | `styler` | `air` |
| `lint` | `false` | `false` | Always on |
| `lint_changed_files_only` | `true` | `true` | `true` |
| `lint_error_on_lint` | `false` | `false` | `false` |
| `limit_parallel` | `false` | `false` | Not applicable |
| `run_tests` | Not applicable | `false` | Not applicable |

The table shows the defaults in v3.3.0. Both formatters accept the
`style` input values `styler` and `air`. See the workflow definitions
for the current inputs and permissions. Pin a release or commit SHA
appropriate for your repository.

## Contributing

Guidelines for contributing to the repository. Contributions should be done entirely on GitHub. Follow these steps:

1. **Fork the Repository:** Click the "Fork" button at the top right of the repository page to create a copy of the repository in your GitHub account.
1. **Create a New Branch:** Navigate to your forked repository and click the "Branch" dropdown. Type a new branch name (e.g., feature-branch) and click "Create branch".
1. **Make Your Changes:** Use the GitHub web interface or clone the repository to your local machine to make your changes.
1. **Commit Your Changes:** If using the web interface, navigate to the file you modified, click the "Commit changes" button, and provide a commit message (e.g., Add some feature). If using a local clone, commit your changes and push them to your forked repository.
1. **Open a Pull Request:** Go to the original repository and click the "Pull requests" tab. Click the "New pull request" button, select your branch, and click "Create pull request". Provide a title and description for your pull request.
