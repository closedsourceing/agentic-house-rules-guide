# 0001: Structure by topic, with reading paths per role

Status: accepted
Date: 2026-12-30 (proposed on 2026-12-28)
Decided by: the owner

## Problem
Developers and architects both use this guide. They share most topics, but not the order or the depth. The first version also had little about architecture itself, although this is the core message.

## Options
1. One folder per role.
2. One folder per topic, and a reading path per role in the README.
3. One long document.

## Decision
Option 2. Each topic has one home, so nothing is explained twice. Roles are only paths through the same pages.

Since version 0.18.0, there is also [one page for each role](../docs/5-company-pilot/4-from-prototype-to-product/from-prototype-to-product.md#the-roles). It does not change this decision: a role page says what this role should do and what not, and links to the topic pages for the details.

## Consequences
- Good: a fact is corrected in one place, and a developer who becomes an architect stays in the same guide.
- Bad: readers must follow a path across folders, and links must be kept correct.
- Bad: a role page can slowly start to explain a topic again. The review must watch for it.
- How we notice if it was wrong: readers ask where to start, or the same text appears twice.

## We would change this if
The two paths have almost no pages in common.
