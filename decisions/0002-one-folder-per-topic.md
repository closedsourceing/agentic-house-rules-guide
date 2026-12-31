# 0002: One folder per topic, also inside a chapter

Status: accepted
Date: 2026-12-29
Decided by: the owner

## Problem
[Decision 0001](0001-structure-by-topic.md) sorts the guide by topic, but a chapter was still one folder with up to seven pages. The code of the approval screen had the same problem: a feature file, its steps and its data were in three places.

## Options
1. One folder per chapter or project, with many files in it.
2. One folder per topic. In the docs, the page is its `README.md`.
3. One folder per topic, and the page keeps its own file name.

## Decision
Option 3, for the pages in `docs/` and for the code of the approval screen. The page has the name of its folder, without the number: `4-failure-modes/failure-modes.md`. The owner wants a clean knowledge graph, and with option 2 most pages in it would be called "README".

The overview pages of the chapters, the templates and the decisions follow the same rule. Only a few pages are still called `README.md`: the front page, `skills/` and the examples, because people open these folders directly on GitHub.

The chapters and the three projects stay, because they are the larger groups.

These stay as they are: the templates (files to copy), the decisions (one short file each), and Kettle Lane (one topic, and used for a measured test).

## Consequences
- Good: pictures, examples and tests can live next to their topic. The graph shows the name of every topic.
- Bad: longer paths. GitHub does not show the page when somebody opens a folder in `docs/`. They need one more click.
- How we notice if it was wrong: most folders still hold one single file after a year.

## We would change this if
Most readers open the folders on GitHub and do not find the page. Then option 2 is better.
