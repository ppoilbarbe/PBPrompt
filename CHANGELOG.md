# Changelog

All notable changes to PBPrompt are documented here.
This project adheres to [Semantic Versioning](https://semver.org/) and
the format is based on [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

### Added

- **CI**: new `rerun-missing-runner.yml` workflow that automatically re-runs the failed
  jobs of a CI run (up to 10 attempts in total) when GitHub had no runner
  available, a frequent problem with macOS. Genuine failures and cancelled
  runs are not retried.

### Removed

- **CI**: releases no longer include `pbprompt-x.y.z.tar.gz` and `.zip`; use
  the "Source code" archives that GitHub adds to every release. `make srcdist`
  remains available locally.

### Fixed

- **Source archives**: `make srcdist` now uses `git archive`, so the archives
  contain only the files tracked by Git. They had grown to over 400 MB by
  including the whole `.pixi/` environment. Compiled `.mo` files are no longer
  included: run `make translations` after extracting.

## [1.11.0] – 2026-12-25

### Added

- **Packaging**: the PyInstaller build now embeds a native icon
  (`pbprompt.ico` on Windows, `pbprompt.icns` on macOS), synced from the
  PBIcons reference project.
- **Environment**: `pyproject.toml` now carries `[tool.pixi.workspace]`,
  `[tool.pixi.dependencies]`, and `[tool.pixi.pypi-dependencies]`, and
  `pixi.lock` is committed — the project environment is defined and pinned
  entirely through pixi (conda-forge + PyPI resolved together).

### Changed

- **Icons**: `make update-icons` (new target, backed by the new
  `tools/update_icons.py`) syncs the toolbar/action SVG icons and the new
  `pbprompt.ico`/`pbprompt.icns` byte-for-byte from the PBIcons reference
  project (local checkout or GitHub).
- **Toolbar icons**: `delete.svg`, `duplicate.svg`, `help-about.svg`,
  `open.svg`, `preferences-system.svg`, `quit.svg`, `zoom-fit.svg`,
  `zoom-height.svg`, `zoom-in.svg`, `zoom-original.svg`, `zoom-out.svg` and
  `zoom-width.svg` refreshed from PBIcons, dropping a stale
  `style="width:100%;height:100%"` override no longer present upstream.
- **Environment tooling**: migrated the project environment from conda to
  [pixi](https://pixi.sh). `make venv` now installs pixi (if absent) and
  runs `pixi install` instead of `conda env create`; the `CONDA_RUN`
  Makefile variable now wraps `pixi run` (name kept for compatibility with
  the existing `NOCONDA=1` escape hatch). CI (`.github/workflows/ci.yml`)
  now sets up the environment via `prefix-dev/setup-pixi` instead of
  `mamba-org/setup-micromamba`, and the editable install of the package is
  handled automatically by the `pbprompt` pypi-dependency entry rather than
  a dedicated `pip install -e . --no-deps` step. The CI test job no longer
  runs a Python 3.11/3.12 matrix; it now runs once against the single
  pixi-pinned version (3.12).
- Installation instructions (`README.md`, `CONTRIBUTING.md`,
  `docs/installation.rst`, `docs/development.rst`) and reference files
  (`CLAUDE.md`, `claude_prompt.txt`, `claude_summary.txt`) updated to
  describe the pixi workflow instead of conda.

### Removed

- `environment.yml`, superseded by the `[tool.pixi.*]` sections in
  `pyproject.toml`.

### Fixed

- **Google Translate**: translations no longer fail with "You made too many
  requests to the server". `deep-translator` scrapes a Google web page that
  now redirects to a CAPTCHA; the back-end calls Google's (still unofficial)
  JSON endpoint directly instead. Line breaks are preserved and texts longer
  than 5,000 characters are accepted.
- **CI**: the macOS executable is now built on `macos-latest` (Apple Silicon)
  instead of `macos-14`, a runner image retired by GitHub.

## [1.10.0] – 2026-07-26

### Added

- Translation locking: each Local/English cell can be locked to mark it as a
  reference text that must never be overwritten by an automatic translation
  (F6/F7), without ever preventing manual editing. A locked cell is shown
  with a light red background; right-clicking a Local/English cell adds
  "Lock translation" / "Unlock translation" entries to the context menu
  (applied to the whole selection when relevant, grayed out when a no-op).
  `_on_translate` now skips a row whose destination is locked *before*
  calling the translation service (no wasted API call, no per-row dialog)
  and reports the skipped count in the status bar.
- `README.md`: link to the published documentation on
  [Read the Docs](https://pbprompt.readthedocs.io).

### Changed

- Renamed the `locales/` directory to `src/pbprompt/locale/` for consistency
  with other projects; updated all references (`Makefile`, `pbprompt.spec`,
  `i18n.py`, `tools/po_check.py`, `tools/fix_po_files.py`, tests, `README.md`,
  `CONTRIBUTING.md`, Sphinx documentation).
- Renamed the `doc/` directory to `docs/` for consistency with other
  projects; updated all references (`Makefile`, `.readthedocs.yaml`, CI
  workflow, `README.md`, `CONTRIBUTING.md`, reference files).
- Removed the Qt Designer `.ui` files (`about_dialog.ui`, `main_window.ui`,
  `settings_dialog.ui`); the `*_ui.py` files remain the single
  source-controlled UI definitions and are no longer regenerated from them.
- Renamed `setupUi`/`retranslateUi` to `setup_ui`/`retranslate_ui`, and their
  `MainWindow`/`AboutDialog`/`SettingsDialog` arguments to snake_case, across
  the `*_ui.py` files, `main_window.py`, `about_dialog.py`,
  `settings_dialog.py`, and tests. Removed the `N801`/`N802`/`N803`
  per-file-ignore for `src/pbprompt/gui/*_ui.py` in `pyproject.toml`; only an
  inline `# noqa: N801` remains on the `Ui_*` class names (Qt Designer naming
  convention).

### Removed

- `tools/build_qm.sh`: obsolete script compiling `.ui`/`.qrc` files that no
  longer exist.
- `check-xml` pre-commit hook, which only covered the now-removed `.ui`
  files; no other XML file remains in the repository.

### Fixed

- `docs/conf.py`: the `## [Unreleased]` section of `CHANGELOG.md` was
  dropped by the RST changelog generator except for its orphaned
  `### Added`/`### Changed`/... subheadings, which were emitted without
  content and at an incorrect nesting level. `[Unreleased]` is now
  recognised like a dated release and included only when it has actual
  content.

## [1.9.0] – 2026-07-02

### Added

- **`--config DIR`** CLI flag: use an alternate configuration directory instead
  of the platform default (`AppConfig.set_config_dir()` / `config_path()`).
- **`make run ARGS="..."`**: pass extra command-line arguments to the
  application, e.g. `make run ARGS="--config /tmp/x --log-level DEBUG"`.
- Test suite: added `tests/test_image_utils.py` (`gui/image_utils.py`: 0% →
  99% coverage), `tests/test_gui_basic.py`, `tests/test_i18n.py`,
  `tests/test_main.py`, `tests/test_main_window.py`,
  `tests/test_platform_extended.py`, `tests/test_translate_extended.py`, and a
  `TestColumnFilters` class in `tests/test_config.py`. Overall coverage raised
  from ~14% to 82% (357 tests, all green).
- **`tests/conftest.py`**: autouse `_isolated_config_dir` fixture redirects
  `AppConfig.config_path()` to a temporary directory for every test.

### Changed

- **`pyproject.toml`**: pytest `addopts` now enables coverage reporting by
  default (`--cov=pbprompt --cov-report=term-missing`) instead of verbose
  (`-v`) mode.
- **`.pre-commit-config.yaml`**: bumped `ruff-pre-commit` to v0.15.20.
- **`README.md`**: replaced stale PyQt5 references (`pyqt` conda package,
  `pyuic5`/`pyrcc5`, `make ui resources`, `ui_*.py`/`resources_rc.py`) with
  the current PySide6 setup; `claude_prompt.txt`/`claude_summary.txt`
  updated from `pyqtSignal` to `Signal` to match the source.
- **`__main__.py`**: CLI `--help` epilog and `FILE` argument description
  said "YAML file"; corrected to "SQLite file" to match the actual primary
  storage format.
- **`tests/conftest.py`**: renamed the `tmp_yaml` fixture to `tmp_sqlite`
  (it saves a `PromptCollection` via `.save()`, which always writes SQLite,
  not YAML — the old name was misleading).

### Fixed

- **`gui/models.py`**: replaced deprecated
  `QSortFilterProxyModel.invalidateFilter()` with `invalidate()` (the
  suggested `invalidateRowsFilter()` replacement is itself deprecated in this
  Qt version).
- **`gui/image_utils.py`**: replaced deprecated `QMouseEvent.pos()` with
  `event.position().toPoint()`.
- The real user configuration file (`~/.config/pbprompt/config.yaml`) was
  being overwritten by the test suite, because several tests instantiated
  `AppConfig()` directly without redirecting `config_path()`. Fixed by the
  autouse isolation fixture above.
- **`i18n.py`**: `system_language()` returned the raw POSIX locale code
  (`"C"`) as-is on CI runners without `LANG` set, instead of falling back to
  `"en"`, causing `test_i18n.py::TestSystemLanguage::test_returns_string` to
  fail intermittently in CI. Added a regression test
  (`test_fallback_on_posix_c_locale`).
- **`data.py`**: `_connect()` leaked the SQLite connection object (unclosed
  `ResourceWarning`) when opening a non-SQLite file, because
  `PRAGMA journal_mode=WAL` raised `sqlite3.DatabaseError` after
  `sqlite3.connect()` had already succeeded but before the connection was
  returned to `load()`/`save()`'s `try`/`finally`. The connection is now
  closed before the exception is re-raised.

## [1.8.3] – 2026-06-30

### Added

- **`tools/fix_po_files.py`**: normalises `.po` files after `pybabel update`
  (resets `POT-Creation-Date`, strips version from `Project-Id-Version`, removes
  obsolete `#~` entries and `#:` location comments). Called automatically by
  `make merge-po`.
- **`tools/po_check.py`**: `.po` inspection tool using the Babel API (statistics,
  untranslated entries, regex search, two-language diff). Replaces ad-hoc greps.

### Changed

- **Icons — kebab-case filenames**: all SVG icon filenames normalised to
  kebab-case; specific renames: `about.svg`→`help-about.svg`,
  `app_color.svg`→`pbprompt.svg`, `options.svg`→`preferences-system.svg`,
  `refresh-thumbnails.svg`→`refresh-icons.svg`.
- **Icons — unused SVGs removed**: `app_dark.svg`, `app_light.svg`, `close.svg`
  deleted.
- **Icons — lookup mechanic** (`gui/icons.py`): rewritten to match PBPicat:
  `svg_name` parameter is the bare filename (no extension); single lookup chain
  FreeDesktop theme → package SVG file → Qt standard fallback. Removed
  `_FILE_NAME_MAP` and `_color`/`_light`/`_dark` variant logic.
- **Toolbars**: removed explicit `setIconSize(QSize(22, 22))` — icon sizes
  now follow the system/desktop default.
- **Import YAML "Add entries" action**: icon changed to `import-yaml-merged.svg`.
- **`babel.cfg`**: fixed glob pattern from `[python: src/**.py]` to
  `[python: **.py]`; the previous form caused pybabel to look for
  `src/src/**.py` when called with `--input-dirs=src`, leaving the `.pot`
  empty and making all translations obsolete.
- **`make merge-po`**: now runs `tools/fix_po_files.py` after `pybabel update`.
- **`.gitignore`**: added `*.pot` (generated artifact, not tracked).
- **CI** (`.github/workflows/ci.yml`): added `concurrency: cancel-in-progress`;
  `hooks` job extracted as a parallel job with its own pre-commit cache;
  `build-linux`, `build-windows`, `build-macos` now `needs: [test, hooks]`.

### Fixed

- **Translations broken**: `babel.cfg` bug (see above) caused all `.po` entries
  to move to the obsolete section. Translations restored from last good commit;
  four fuzzy zoom-format entries (`+%d%%`, `-%d%%`) corrected via Babel API.
- **About dialog not translated**: `_(__description__)` (variable reference,
  invisible to pybabel) replaced by the string literal; missing translations for
  `"Version:"`, `"Authors:"` and the description string added to all 8 catalogs.
- **ReadTheDocs changelog**: `doc/changelog.rst` is now generated automatically
  from `CHANGELOG.md` at Sphinx build time (`doc/conf.py`), replacing the
  static RST file that had stalled at version 1.0.6. `doc/changelog.rst` is
  gitignored.

## [1.8.2] – 2026-06-24

### Added

- **Portable font bundling in PyInstaller builds**: `fonts-conda-ecosystem`
  (Ubuntu, DejaVu, Inconsolata, SourceCodePro) added to `environment.yml` and
  bundled into the frozen binary via `pbprompt.spec`. A runtime hook
  (`hooks/rthook_fonts.py`) generates a portable `fonts.conf` at startup on
  Linux, pointing to the bundled fonts and including the system
  `/etc/fonts/fonts.conf`, so fontconfig rendering settings (anti-aliasing,
  hinting…) are inherited from the host. `_load_bundled_fonts()` in
  `__main__.py` registers all bundled `.ttf` files into `QFontDatabase` and
  explicitly sets **Ubuntu** as the application font, bypassing fontconfig
  for font selection: the bundled `libfontconfig.so` has its default config
  path hardcoded to the build machine's conda prefix, which does not exist on
  target machines, so font selection cannot rely on fontconfig.

### Fixed

- **Sphinx docs**: Makefile target table completed and corrected; all RST grid
  tables converted to `.. list-table::` to avoid Sphinx parse errors.

## [1.8.1] – 2026-06-24

### Added

- **`src/pbprompt/icons/`**: SVG icons moved into the Python package; loaded
  directly via the new `get_icon_dir()` helper in `gui/icons.py`, which resolves
  the correct path both in normal execution and in PyInstaller one-file bundles
  (`sys._MEIPASS / "pbprompt" / "icons"`). No QRC compilation required.

### Changed

- **UI definition files** (`*_ui.py`): Qt Designer `.ui` files replaced by
  source-controlled pure-Python files (`main_window_ui.py`, `about_dialog_ui.py`,
  `settings_dialog_ui.py`). The `make ui` and `make resources` targets are removed;
  `*_ui.py` files are edited directly.
- **Icons — QRC system removed**: `resources_rc.py`, `resources.qrc`, and the
  `resources/` directory are deleted. `pbprompt.spec` and `pyproject.toml`
  package-data updated to reference `src/pbprompt/icons/`.
- **i18n tooling**: `pot` and `merge-po` Makefile targets migrated from
  `xgettext` / `msgmerge` to `pybabel extract` / `pybabel update`.
  `babel.cfg` updated accordingly.
- **ReadTheDocs `pre_build`**: `make translations` → `make translations NOCONDA=1`
  so `pybabel` is called directly from the RTD pip environment without requiring
  conda.
- **`CLAUDE.md` and `claude_prompt.txt`**: translated from French to English.
- **ruff pre-commit hook** bumped to latest version.
- **Sphinx docs** (`development.rst`, `installation.rst`): updated to reflect the
  current build system — removed obsolete `make ui` / `make resources` / `make bundle`
  targets; documented `make dist` (PyInstaller), `make srcdist`, `make pot`,
  `make merge-po`; replaced Qt Designer `.ui` section with source-controlled
  `*_ui.py` and Icons sections; dropped `gettext`/`msgfmt` from requirements.

### Removed

- **`resources/` directory** (QRC sources and compiled icons): superseded by
  `src/pbprompt/icons/` (direct file loading).
- **`src/pbprompt/gui/resources_rc.py`**: compiled QRC module no longer needed.

## [1.8.0] – 2026-06-01

### Added

- **`tools/git_version.sh`**: new script that outputs the semver string from the
  current Git tag (`v1.2.3` → `1.2.3`) or `dev` when HEAD is untagged or the
  working tree is dirty; called by the `dist` and `srcdist` Makefile targets so
  binaries and source archives carry the real version on clean tagged builds.
- **Image viewer — double-click zoom-to-point**: double-clicking the left mouse button
  zooms in by one step and centers the clicked pixel in the viewport.
- **Image viewer — persistent geometry**: the viewer window size and position are saved
  on close and restored on the next open (stored in `config.yaml` as
  `image_viewer_x/y/width/height`).

### Changed

- **`scripts/` renamed to `tools/`**: all build and maintenance scripts moved to
  `tools/` (`build_linux.sh`, `build_macos.sh`, `build_windows.bat`, `build_qm.sh`,
  `compile_translations.sh`, `bump_version.py`, `extract_changelog.py`,
  `rtd_cleanup.py`); CI, README, docs and reference files updated accordingly.
- **ruff pre-commit hook** bumped to v0.15.13.

### Fixed

- **Image viewer — wheel zoom crash (PySide6 6.x)**: `QWheelEvent.pos()` was removed in
  recent PySide6 releases; replaced with `.position().toPoint()`.
- **CI build — artifact upload failures**: `upload-artifact` paths were hardcoded to
  `dist/pbprompt` / `dist/pbprompt.exe` but `make dist` produces versioned filenames
  (`pbprompt-VERSION-os-arch`).  Fixed upload globs and updated the release rename step
  to match `upload-artifact@v6` path-preservation behaviour.
- **CI build — Windows `.exe` detection in Makefile**: the `EXT=.exe` guard compared
  `$OS` to the literal string `"windows"` but `uname -s` on GitHub Actions Windows
  runners returns `MINGW64_NT-…`.  Replaced with a file-existence check on
  `dist/pbprompt.exe`.

## [1.7.1] – 2026-05-17

### Fixed

- **Settings dialog — language change ignored (PySide6 6.11)**: accessing a Qt enum
  member via a dialog instance (`dlg.Accepted`) raises `AttributeError` in PySide6 6.11
  because enum members are no longer accessible through instance attribute lookup.  The
  exception was silently swallowed by Qt's slot dispatcher, causing the entire
  post-dialog block (`self._config = dlg.config`, `reload_i18n`, `retranslateUi`) to
  be skipped.  Fixed by replacing `dlg.exec() == dlg.Accepted` with `if dlg.exec():`.

## [1.7.0] – 2026-05-13

### Added

- **`pbprompt.spec`**: PyInstaller spec file committed to the repository; preserved by
  `make clean` (`.gitignore` updated with `!pbprompt.spec` exception).
- **`hooks/rthook_ssl.py`**: PyInstaller runtime hook that points `SSL_CERT_FILE` and
  `REQUESTS_CA_BUNDLE` to the bundled certifi CA bundle in frozen builds.

### Changed

- **Makefile — `bundle` renamed `dist`**: the PyInstaller standalone-binary target is
  now called `dist`; the old `bundle` target is removed.
- **Makefile — `dist` renamed `srcdist`**: the source-archive target (`.tar.gz` / `.zip`)
  is now called `srcdist` to avoid the name collision with the PyInstaller target.
- **CI**: all `make bundle` calls updated to `make dist`; `make dist` call for source
  archives updated to `make srcdist`.
- **`CLAUDE.md`**: command table updated to reflect `dist` / `srcdist` renaming.

### Removed

- **`scripts/make_png.py`** and **`pbprompt.png`**: app-icon PNG generation removed;
  the `png` Makefile target, `PNG_OUT` and `SVG_SRC` variables, and the `png`
  dependency in `make all` are all removed.

## [1.6.0] – 2026-05-05

### Changed

- **Migration PyQt5 → PySide6**: the entire codebase now uses PySide6 (LGPL v3) instead
  of PyQt5 (GPL v3).  All scoped enums updated, `pyqtSignal` replaced by `Signal`,
  `exec_()` replaced by `exec()`, `QAction` imported from `QtGui`, build tools updated
  (`pyside6-uic`, `pyside6-rcc`).  The project licence remains MIT (LGPL permits this).
- **Makefile — translations**: `msgfmt` replaced by `pybabel compile` (cross-platform,
  no system gettext required); locale list now lives exclusively in `LOCALE_LANGS`.
- **`environment.yml`**: `pyside6>=6.5` replaces `pyqt>=5.15`; `babel>=2.14` added
  (provides `pybabel`); Python pin relaxed from `=3.11` to `>=3.11`.
- **`pyproject.toml`**: runtime dependency updated to `PySide6>=6.5`; `Babel>=2.14`
  added to dev extras.
- **CI**: replaced `actions/setup-python` + pip + apt-get with
  `mamba-org/setup-micromamba` using `environment.yml`; all build steps now driven by
  `make` targets (`all`, `test`, `docs`, `bundle`, `dist`) with `NOCONDA=1`;
  `QT_QPA_PLATFORM=offscreen` set globally; Python matrix injected via
  micromamba `create-args`; `--channel-priority strict` enforced on all env
  creations; `pip install -e .` moved to a dedicated step so it runs on every
  invocation including cache restores.
- **`environment.yml`**: `defaults` channel removed; only `conda-forge` used.

### Fixed

- **Image viewer — keypad shortcuts**: `Ctrl+KP+` / `Ctrl+KP−` raised `TypeError` in
  PySide6 because `int(KeyboardModifier)` is not supported; fixed by using `.value`.

### Added

- **`scripts/make_png.py`**: generates `pbprompt.png` (128×128 app icon) from the SVG
  source via PySide6; integrated into `make all` as the `png` target.

## [1.5.1] – 2026-05-03

### Added

- **German translation (`de`)**: complete UI translation; `LOCALE_LANGS` updated in
  Makefile to include `de`.

## [1.5.0] – 2026-04-20

### Added

- **Image viewer — zoom to cursor**: mouse wheel zoom now keeps the pixel under the
  cursor centred in the viewport (best approximation when scrollbar limits apply).
- **Image context menu — Copy image**: copies the full stored image to the system
  clipboard (`Ctrl+C`).
- **Image context menu — Save image to file…**: saves the image to a user-chosen file;
  the file-type filter and default extension are derived from the stored format (JPEG
  or PNG); raw bytes are written without recompression.
- Copy, Save and Clear image context-menu actions are now disabled when the cell
  contains no image.

### Fixed

- **Makefile `translations` target**: was declared `.PHONY` without file dependencies,
  causing all `.mo` files to be recompiled on every `make all` even when no `.po` had
  changed.  Now uses a pattern rule (`%.mo: %.po`) so only modified locales are rebuilt.

## [1.4.0] – 2026-04-18

### Added

- **Persistent column filters**: filter field values are saved to `AppConfig.column_filters`
  on close and restored on next launch (keys: `ai`, `group`, `name`, `local`, `english`).
- **CI: auto-deactivate old RTD versions**: `.github/workflows/ci.yml` now calls
  `scripts/rtd_cleanup.py` after each release to deactivate superseded ReadTheDocs versions.
- **F1 shortcut** for Help → About dialog.
- **Ctrl+R shortcut** for Tools → Refresh Thumbnails.
- **Filter field tooltips**: each column filter QLineEdit now shows a tooltip explaining
  that regular expressions are supported.
- **IMAGE header tooltip** enhanced with keyboard shortcuts hint
  (Enter: load from file · Ctrl+V: paste · Backspace: clear).

## [1.3.2] – 2026-04-13

### Changed

- README: clarify project goal.

### Fixed

- ReadTheDocs build: pin Sphinx version to fix versioning issues.

## [1.3.1] – 2026-04-13

### Added

- **CLAUDE.md**: operational instructions for Claude Code (commands, critical rules,
  git workflow, i18n, RST/Sphinx, maintenance of reference files).

### Fixed

- **ReadTheDocs build**: add `gettext` to `apt_packages` in `.readthedocs.yaml` so
  that `msgfmt` is available when `make translations` runs in the pre-build step.

## [1.3.0] – 2026-04-13

### Added

- **Multi-row image clear**: clearing an image now applies to all selected rows;
  falls back to the current row when nothing is selected.
- **Image clear confirmation**: a `QMessageBox.question` dialog (default: No)
  asks for confirmation before clearing, showing the number of affected rows.

### Changed

- Image-clear keyboard shortcut changed from `Del` to `Backspace` to eliminate
  the conflict with `Del` (delete row); context menu hint updated accordingly.

### Fixed

- CI release pipeline: `extract_changelog.py` was silently writing to
  `$GITHUB_OUTPUT` instead of stdout (the env var is always set on GitHub
  runners), so `--notes-file` received an empty stream. Script simplified to
  always print to stdout; CI step uses a temp file instead of process
  substitution.

## [1.2.0] – 2026-04-13

### Added

- **Persistent last-used directories**: the application now remembers the last
  directory used for YAML import (`last_import_dir`), YAML export
  (`last_export_dir`), and image loading (`last_image_dir`); the stored path is
  offered as the default in the file dialog on the next open.
- **Image column keyboard shortcuts**: `Return`/`Enter` opens the load-from-file
  dialog, `Ctrl+V` pastes from the clipboard, `Del` clears the image; shortcuts
  are also shown in the right-click context menu.
- **Settings dialog tooltips**: descriptive tooltips added to all settings fields
  (language selectors, translation service, API credentials, thumbnail dimensions).
- Four new tests for `last_import_dir` / `last_export_dir` / `last_image_dir`
  round-trip persistence in `AppConfig` (87 tests total).

### Fixed

- Image delegate: clearing the `HasDecoration` feature flag instead of assigning
  a null `QPixmap` prevents `QPainter::begin` errors on some platforms.
- Image preview in file dialog: `max(size − 8, 1)` guard prevents a zero-size
  crash in `QPixmap.scaled()` when the dialog is very small.
- CI release pipeline: `extract_changelog.py` was silently writing to
  `$GITHUB_OUTPUT` instead of stdout when called via process substitution,
  producing an empty release body. The script now always prints to stdout;
  the CI step uses a temp file instead of process substitution.

## [1.1.0] – 2026-04-12

### Added

- **Test suite**: comprehensive coverage for `pbprompt.config` (28 tests, 100 %)
  and `pbprompt.data` (41 tests, 100 %); 83 tests total, all green.
- `pytest-xvfb >= 3.0` added to dev extras — starts a private Xvfb virtual
  framebuffer automatically on Linux so PyQt5 tests run headless without
  `xvfb-run` or `QT_QPA_PLATFORM=offscreen`.

### Changed

- CI: GitLab CI configuration (`.gitlab-ci.yml`) removed; GitHub Actions is the
  sole CI pipeline.
- Documentation installation (conda): `pytest-xvfb` now installed via
  `conda create` (available as a conda package); `deep-translator` remains pip-only.
- Documentation development: *Running tests* section updated to explain the
  `pytest-xvfb` rationale.

### Fixed

- **Sphinx documentation** (`make clean all docs` now produces 0 warnings, 0 errors):
  - `doc/_static/` directory created to suppress the `html_static_path` warning.
  - `platform/windows.py`: unexpected indentation in module docstring corrected.
  - `translate/libretranslate.py`: docstring converted from NumPy style to Google
    style (`napoleon_numpy_docstring = False`).
  - `gui/models.py`: explicit `#:` docstrings added to the `collection_modified`
    and `cell_copied` PyQt signals (suppresses `*args` RST emphasis warning from
    autodoc).

## [1.0.6] – 2026-04-12

### Changed

- Organisation renamed from **PBSoft** to **PBMou** throughout all source files,
  licences, translations, and documentation.
- Copyright year corrected to 2026 in all project-owned files.
- CI: build jobs (`build-linux`, `build-windows`, `build-macos`) and the `docs`
  job now run on every push, not only on semver tags. ReadTheDocs trigger moved
  to tag-only. GitHub Release creation remains tag-only.
- CI: migrate all `actions/checkout` steps to **v5** (Node.js 24); add
  `FORCE_JAVASCRIPT_ACTIONS_TO_NODE24: "true"` workflow-level env var to cover
  remaining actions ahead of the June 2026 Node.js 20 deprecation deadline.
- macOS bundle identifier updated to `com.pbmou.pbprompt`.
- **About dialog**: label changed to *Authors* (plural); **Claude (Anthropic)**
  added alongside PBMou.
- `doc/_build/` added to `.gitignore`.

### Fixed

- **Thumbnail column**: when a thumbnail was narrower than the column, the image
  appeared twice — once left-aligned (drawn by `CE_ItemViewItem` from the
  `DecorationRole` pixmap) and once centred (drawn manually by the delegate).
  The ghost image on the left is now suppressed by clearing
  `opt.decorationPixmap` and the `HasDecoration` feature flag before calling
  `drawControl`.

## [1.0.5] – 2026-04-11

### Fixed

- Switch macOS CI runner from `macos-13` (Intel x86_64, being deprecated on the
  free tier) to `macos-14` (Apple Silicon arm64/M1), which is faster and more
  reliably available.  The macOS release binary is now `pbprompt-vX.Y.Z-macos-arm64`.
- Add `timeout-minutes: 30` to the `build-macos` job to fail fast instead of
  hanging indefinitely if the runner is slow.

## [1.0.4] – 2026-04-11

### Fixed

- `PromptCollection.__init__()` now accepts an optional `entries` parameter
  (`list[PromptEntry] | None`), restoring the API expected by the test suite.
- `test_save_and_load` updated to use `.sqlite` extension (consistent with the
  SQLite-first storage model).
- `test_load_empty_file` rewritten to create a valid empty PBPrompt database via
  `PromptCollection().save()` instead of an empty YAML file, which now correctly
  raises `ValueError`.  All 31 tests pass.

## [1.0.3] – 2026-04-11

### Fixed

- Apply all pending ruff format and lint fixes that were missing from the 1.0.2
  release: import ordering (`detect_image_format`, `generate_thumbnail`), line
  wrapping for long expressions, blank lines after local imports, and inline
  comment spacing.  `pre-commit run --all-files` now passes cleanly on every
  tracked file.
- Add explicit rule to the project spec: `pre-commit run --all-files` must
  return exit code 0 and must not modify any file before any commit or release.

## [1.0.2] – 2026-04-11

### Fixed

- Pre-commit hooks updated (`pre-commit-hooks` v6.0.0, `ruff` v0.15.10); all
  ruff lint and format errors corrected (E501 lines shortened, auto-formatted
  files committed).

## [1.0.1] – 2026-04-11

### Added

- **Automated multi-platform releases** – pushing a `vX.Y.Z` tag now triggers
  a full release pipeline on both GitHub Actions and GitLab CI: tests run,
  standalone executables are built for Linux (amd64), Windows (amd64), and
  macOS (x86\_64 / Rosetta), and a release is published automatically with the
  matching changelog section as description and all assets attached.
- `scripts/extract_changelog.py` – standalone helper that parses `CHANGELOG.md`
  and extracts the release notes for a given version.  Used by both CI
  pipelines; also writes a GitHub Actions `notes` output variable when
  `$GITHUB_OUTPUT` is set.

## [1.0.0] – 2026-04-11

### Added

- **Six-column prompt table** – AI, Group, Name, Image, Local language, English.
- **IMAGE column** – thumbnail display in the grid; double-click shows full image;
  right-click context menu: Load from file, Paste, Clear; drag & drop supported.
  Full image stored as SQLite BLOB; thumbnail auto-generated on import.
  YAML export encodes the full image as Base64; thumbnails are not exported.
  Thumbnail size (width × height) is configurable in Settings (default 64 × 64 px).
  *Refresh Thumbnails* action in the Tools menu regenerates all thumbnails.
- **YAML deduplication on import** – rows whose five text fields exactly match an
  existing entry are skipped; prevents duplicating a database by importing the same
  file twice.
- **Image file dialog with preview** – the Load Image dialog shows a live thumbnail
  of the selected file before confirming.
- **Multi-line inline editor** – `Enter` confirms; `Ctrl+Enter` / `Shift+Enter`
  inserts a real newline; `Tab` / `Shift+Tab` moves to the adjacent cell.
- **Per-column regex filtering** with AND logic across all text columns.
- **Multi-key column sort** with automatic sub-sort (e.g. AI → Group → Name).
- **SQLite persistence** (WAL mode) with automatic schema migration.
- **YAML import / export** – `Ctrl+I` (add), `Ctrl+Shift+I` (replace all),
  `Ctrl+E` (export).
- **12 translation services** via deep-translator + custom Reverso adapter.
- **Duplicate row** – toolbar button and `Ctrl+D` shortcut to duplicate the current
  row and insert it immediately below.
- **Current cell highlight** – the active cell is visually distinguished from other
  cells in the selected row by a coloured 2-px border.
- **argparse CLI** – `--version`, `--log-level`, and an optional `FILE` positional
  argument.  A file on the command line takes priority over the auto-loaded last
  file; read errors show an informative dialog.
- **SVG icons** – custom 24 × 24 outline icons for all toolbar actions with a
  four-level fallback chain (desktop theme → QRC → filesystem → Qt standard).
- **Semver version management** – `scripts/bump_version.py` and Makefile targets
  `bump-patch`, `bump-minor`, `bump-major`.
- **Seven UI languages** – English, Français (fr), Español (es), Italiano (it),
  Русский (ru), Tiếng Việt (vi), 中文(简体) (zh\_CN).
- **Dynamic language discovery** – the Settings display-language combo is built at
  runtime by scanning compiled `.mo` files; no hard-coded list required.
- **"System default" option** – both display-language and translation-language
  combos offer *System default* (`""` in config) as the first and default item.
- **Local language column header** – shows the actual language name and code
  (e.g. *Français (fr)*) from startup and after a language change.
- **PyInstaller support** – `get_locale_dir()` in `i18n.py` resolves `locales/`
  correctly from both normal execution and PyInstaller one-file bundles.
- **Makefile `dist` target** – produces `dist/pbprompt-x.y.z.tar.gz` and
  `dist/pbprompt-x.y.z.zip`.
- **Makefile `help` target** – lists all targets with descriptions in colour.
- **Sphinx documentation** published on Read the Docs.
- `LICENSES` file with full license texts for all dependencies.
- `CONTRIBUTING.md` contributor guide.

### Fixed

- `setContentsMargins` called with a single argument (Qt6-only form) caused a
  `TypeError` at startup; fixed by using four separate margin properties in the
  `.ui` file.
- XML comments inside `<layout>` elements caused pyuic5 to crash; all comments
  removed from `.ui` files.
- Custom widget subclass `PromptTableView` was missing from the
  `<customwidgets>` declaration in `main_window.ui`, causing an `AttributeError`
  at startup.
- `bump_version.py` failed to update `pyproject.toml` because `^` requires
  `re.MULTILINE`; flag added.
- Makefile `dist` used `read -d ''` (bash-only); replaced with POSIX `read -r`.
- `VERSION` in Makefile was empty when `__version__` used double quotes; `sed`
  pattern updated to handle both quote styles.
- `build-backend` set to the legacy setuptools backend incompatible with
  setuptools ≥ 68; changed to `"setuptools.build_meta"`.
