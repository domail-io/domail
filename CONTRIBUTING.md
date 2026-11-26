# Contributing to Domail Open Source

We welcome community contributions to improve our documentation, integration examples, OpenAPI schemas, and the `domail-cli` tool.

## Code of Conduct

Please be respectful and constructive in all discussions, pull requests, and issue reports.

## How to Contribute

### 1. Reporting Bugs & Suggesting Enhancements
- Search existing issues to prevent duplicates.
- Use our [Issue Templates](https://github.com/domail-io/domail/issues/new/choose).
- Provide minimal reproduction steps and code snippets.

### 2. Improving Documentation
- The documentation lives under `docs/` and is built using [MkDocs Material](https://squidfunk.github.io/mkdocs-material/).
- To test documentation locally:
  ```bash
  pip install mkdocs-material
  mkdocs serve
  ```
- Ensure links, headings, and code blocks format cleanly before opening a pull request.

### 3. Adding or Updating Examples
- All examples under `examples/` must use environment variables (`DOMAIL_URL`, `DOMAIL_WS_USERNAME`, `DOMAIL_WS_PASSWORD`). Never commit credentials or live tokens.
- Ensure automated verification commands (`mvn test-compile`, `dotnet build`, `go test ./...`) succeed hermetically.

### 4. Pull Request Process
1. Fork the repository and create a feature branch (`git checkout -b feature/my-enhancement`).
2. Commit clear, focused changes following standard commit conventions.
3. Open a Pull Request targeting the `develop` branch.
4. Verify that automated CI checks pass.

All contributions are provided under the project's [MIT License](LICENSE).
