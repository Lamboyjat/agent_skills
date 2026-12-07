# Engineering references

## Repository layout

| Decision | Apply the guidance | Primary source |
| --- | --- | --- |
| Where should an installable Python package live? | A `src/<package>/` layout makes development depend on installing the package and helps expose accidental imports from the checkout. Flat layout supports running code directly from the project root. Choose based on the intended consumer and check what the wheel actually contains. | [Python Packaging Authority, src layout vs flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/) |
| Should two TypeScript directories become separate build projects? | Consider project references when the directories have a real dependency direction and benefit from separate compilation. Referenced projects need compatible `composite` and declaration settings. A feature folder within one build can stay an ordinary module. | [TypeScript Handbook, Project References](https://www.typescriptlang.org/docs/handbook/project-references.html) |
| Does a Go command need a directory hierarchy? | Start a standalone command at the module root. Use `cmd/` when grouping multiple commands is useful and `internal/` for packages whose import visibility should be restricted. | [Go team, Organizing a Go module](https://go.dev/doc/modules/layout) |
| How should an analysis be organized? | Preserve original inputs, record transformations in code, and keep generated results distinguishable from source data. Give collaborators a small example and the command that reproduces it. | [Wilson et al., Good enough practices in scientific computing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005510) |

## Design and review

- **Module ownership.** When choosing between two ways to split code, change one design assumption on paper. Count the places that must know about it. A module that hides the assumption lets its callers remain stable. [David Parnas, On the Criteria To Be Used in Decomposing Systems into Modules](https://www.cs.lafayette.edu/~gexia/cs301/resources/parnas.html).
- **Style disagreements.** Apply explicit project rules and weigh suggestions by their effect on readability and compatibility. In a review, distinguish a demonstrable problem from an optional preference. [PEP 8, A Foolish Consistency](https://peps.python.org/pep-0008/#a-foolish-consistency-is-the-hobgoblin-of-little-minds) and [Google Engineering Practices, What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html).
- **Tests that survive refactoring.** Exercise a published behavior through the interface its consumers use. Choose inputs and expected outcomes that a reader can understand independently of the implementation. [Software Engineering at Google, Unit Testing](https://abseil.io/resources/swe-book/html/ch12.html).
