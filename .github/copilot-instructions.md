# Copilot Instructions

These instructions guide GitHub Copilot when working in this repository.

## Project Context

This is a **beginner-friendly educational course** teaching GitHub Copilot CLI. The repo contains Markdown chapters (00–07), Python/C#/JavaScript sample apps, and supporting assets (images, demo GIFs, glossary). It is **not** a software product — it is technical courseware.

## Architecture

- The root `README.md` links the sequential chapters (00–07). Each chapter teaches a Copilot CLI workflow using course text, runnable examples, assignments, and demo assets.
- The primary learning sample is the Python book collection app. `book_app.py` is its CLI entry point, `books.py` contains the book model and collection/persistence logic, and `utils.py` contains menu, input, and display helpers.
- JavaScript and C# versions of the book collection app are separate implementations with their own tests; they are not shared libraries.
- `.github/scripts/` contains course-content tooling. The root npm `release` script generates demo recordings and verifies their GIFs.

## Writing Conventions

- **Audience**: Beginners with no AI/ML experience. Explain every technical term on first use.
- **Tone**: Friendly, encouraging, practical. Avoid jargon without explanation.
- **Examples**: All code blocks and `copilot` commands must be copy-paste ready. Test them mentally before including.
- **Naming**: Use kebab-case for session names, file names, and identifiers (e.g., `book-app-review`, not `book app review`).
- **Command syntax**: Standardize flag format — use `--flag=value` consistently when a value is required, `--flag` when boolean.
- **Precision**: Don't over-specify tool behavior that may vary across shells or OS. Describe what the user will see, not implementation details.
- **Fallbacks**: When referencing tool version requirements (e.g., `gh` CLI version), always include upgrade instructions or a manual alternative.

## Content Conventions (from PR review patterns)

These patterns were mined from actual PR review feedback and represent recurring maintainer expectations:

- When showing multi-step workflows, ensure all prerequisite steps are included (e.g., `git add` before `git diff --staged`).
- When introducing a concept with an example, use consistent naming throughout the section — don't mix kebab-case and quoted names.
- When describing a command's behavior, match the level of specificity in the official release notes — don't state behavior that may differ across environments.
- If a feature requires a minimum tool version, mention the version AND provide a fallback path for users who can't upgrade yet.

## Sample Code Conventions

- **Primary sample**: Always use `samples/book-app-project/` (Python) for examples in chapters.
- **Test framework**: pytest — test files go in `samples/book-app-project/tests/` and follow `test_*.py` naming.
- **Python version**: 3.10+ (per `samples/book-app-project/pyproject.toml`).
- **Intentional bugs**: Files in `samples/book-app-buggy/` and `samples/buggy-code/` contain **deliberate bugs** for exercises. Never fix them.

## Build, Test, and Lint

Run repository commands from the repository root unless noted.

- Install root npm dependencies with `npm install`.
- Generate demo tapes/GIFs and verify them with `npm run release`. This requires VHS, ffmpeg, tesseract, gifsicle, and a signed-in Copilot CLI.
- Run the chapter-header generator with `npm run release:ci`.
- There is no root lint or test script configured in `package.json`.

Run tests for each sample with its own toolchain:

```bash
# Python (pytest)
python -m pytest samples/book-app-project/tests/
python -m pytest samples/book-app-project/tests/test_books.py::test_add_book

# JavaScript (Node's built-in test runner)
cd samples/book-app-project-js
npm test

# C# (xUnit)
dotnet test samples/book-app-project-cs/Tests/BookApp.Tests.csproj
dotnet test samples/book-app-project-cs/Tests/BookApp.Tests.csproj --filter "FullyQualifiedName~AddBook_ShouldAddAndPersist"
```

Build the C# sample with `dotnet build samples/book-app-project-cs/BookApp.csproj`. The Python and JavaScript samples do not define a separate build step.

## Cross-File Conventions

- The scoped rules in `.github/instructions/python-standards.instructions.md` apply to Python files: type hints on every function signature, PEP 8, specific exception handling, and input validation.
- Python tests belong in `samples/book-app-project/tests/`. They redirect `DATA_FILE` to a temporary file so tests do not change the sample's `data.json`.
- When changing the primary sample, keep its tests and the chapters that teach from it consistent. The maintenance matrix below identifies related files for other changes.

## Chapter Structure

Every chapter (00–07) follows the same pattern in its `README.md`:

1. Real-World Analogy
2. Core Concepts
3. Hands-On Examples
4. Assignment
5. What's Next

Do not deviate from this structure when editing or adding chapter content.

## Markdown Formatting

- Use standard GitHub-Flavored Markdown.
- Images go in the repo-root `assets/` directory.
- Use relative links for cross-chapter references (e.g., `../03-development-workflows/README.md`).
- Emoji usage is encouraged for section headers (matching existing style).

## Maintenance Matrix

| Change Made | Files to Update |
|---|---|
| New chapter added | `README.md` (course table), `AGENTS.md` (structure table), `assets/learning-path.png` |
| Chapter content updated | The chapter's `README.md`, verify cross-references in adjacent chapters |
| New sample app variant added | `AGENTS.md` (structure table), `samples/` directory, relevant chapter references |
| Sample app code changed | `samples/book-app-project/tests/` (update/add tests), chapters referencing that code |
| Bug intentionally added to buggy samples | `samples/book-app-buggy/` or `samples/buggy-code/` only — do NOT update tests |
| New skill added | `.github/skills/{skill-name}/SKILL.md`, `samples/skills/` (example copy), Chapter 05 |
| New agent template added | `samples/agents/`, Chapter 04 |
| New MCP config added | `samples/mcp-configs/`, Chapter 06 |
| Glossary term introduced | `GLOSSARY.md` — add definition in alphabetical order |
| npm scripts changed | `package.json`, `AGENTS.md` (build section) |
| Devcontainer updated | `.devcontainer/devcontainer.json`, Chapter 00 (setup instructions) |
| Image or banner changed | `assets/` directory, any README referencing the image |
| Copilot CLI version requirements change | Chapter 00, Chapter 01, `.devcontainer/devcontainer.json` |
