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

## Contributing

Guidelines for contributing to the repository. Contributions should be done entirely on GitHub. Follow these steps:

1. **Fork the Repository:** Click the "Fork" button at the top right of the repository page to create a copy of the repository in your GitHub account.
1. **Create a New Branch:** Navigate to your forked repository and click the "Branch" dropdown. Type a new branch name (e.g., feature-branch) and click "Create branch".
1. **Make Your Changes:** Use the GitHub web interface or clone the repository to your local machine to make your changes.
1. **Commit Your Changes:** If using the web interface, navigate to the file you modified, click the "Commit changes" button, and provide a commit message (e.g., Add some feature). If using a local clone, commit your changes and push them to your forked repository.
1. **Open a Pull Request:** Go to the original repository and click the "Pull requests" tab. Click the "New pull request" button, select your branch, and click "Create pull request". Provide a title and description for your pull request.

## Local validation

Install the development tools with
`python -m pip install -r .github/scripts/requirements.txt`.
Run `pre-commit install` to check changes before committing, or
`pre-commit run --all-files` to check the whole repository.

CI runs the same hooks against changed files and validates all workflows.
Manual runs check the entire repository. Security findings from Zizmor are
reported during the initial rollout; scheduled link and security checks run
weekly. The Actionlint compatibility shim is temporary until upstream supports
the `$/` syntax.
