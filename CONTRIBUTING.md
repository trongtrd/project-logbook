# Help improve Project Logbook

## No code needed

[Report a failure](https://github.com/trongtrd/project-logbook/issues/new?template=failure.md) in English or Vietnamese. Replace real documents, names and paths with invented details. Include the app, operating system, logbook version and smallest request that reproduces the problem. Tell us if the agent asked for permission and whether files changed.

You can also review the [example](examples) or suggest clearer wording in either language. If you test a desktop app, describe whether you supplied the instructions yourself or the app found them automatically.

## Make a change

1. Work on a branch. Reproduce the issue with a minimal invented project. For agent behaviour, use the [trial guide](tests/trials/README.md). Agent trials require a separate CLI, credentials and usage allowance.
2. Run `python -m unittest discover tests`. The checker and core tests use Python 3.8+. Python 3.10+ and `python-docx` enable the trial fixture tests.
3. If copied rules or scripts change, update the version, changelog, example and upgrade tests. Keep earlier fixtures unchanged.
4. Keep both READMEs aligned, and both versions of `examples/industry-report.md`. Run `python tools/draw_images.py` on Python 3.10+ for SVGs. For the social card use `python tools/draw_images.py --png` on Windows with Pillow and Segoe UI. Review both layouts in both themes.
5. In the pull request, list what changed, what you verified, failures and any skipped checks. Credit sources and retain the MIT licence. Never include private logs or real project files.

## Credits

Some working methods are adapted from [Matt Pocock's skills](https://github.com/mattpocock/skills), [project-handoff](https://github.com/davidefornelli/project-handoff-skill), [project-harness](https://github.com/petar-nauka/project-harness), [yao-meta-skill](https://github.com/yaojingang/yao-meta-skill) and [dao-skill](https://github.com/gnipbao/dao-skill), all under the MIT licence.
