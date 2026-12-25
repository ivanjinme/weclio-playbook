# Weclio DOCX skill

A standalone Pi skill for creating, editing, and validating Word documents. It has no dependency on the tox package and does not bundle or install the npm `docx` library. See [SKILL.md](SKILL.md) for task-specific dependencies.

## Use from a checkout

From the project where you want the skill, run `pi install -l /absolute/path/to/general/skills/docx`. Load only one `docx` skill to avoid a name collision with an existing global copy.

## Upstream

Based on [Anthropic's DOCX skill at `e4bb5d9`](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/docx). The upstream [Apache 2.0 license](LICENSE.txt) is included.

Weclio changes: report LibreOffice timeouts as errors, declare missing comment namespaces, reject unresolved comment references even without a comments part, and recognize chart/theme schema paths on Windows. Documentation clarifies tool dependencies and what auto-repair does. The Python tests are independent of tox and do not require LibreOffice or Pandoc.

Full XSD validation of core document metadata uses upstream Dublin Core schema imports and can time out if they are unreachable. This does not affect the standalone TRA export workflow.

From the general repository root, with `defusedxml` and `lxml` available:

```sh
python -B -m unittest discover -s skills/docx/tests -v
```
