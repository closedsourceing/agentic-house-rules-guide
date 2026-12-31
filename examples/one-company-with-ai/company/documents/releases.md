# Releases and environments

**Releases.** One release per month. One person does it by hand, from their own computer. Nobody else has done it before.

**Pipeline.** It builds the three applications. It does not run the unit tests. Snag List and Site Diary have some unit tests, Crane Calendar has none.

**Environments.** All three applications share one test environment. It contains a copy of the production database from last year. A new environment is set up by hand and takes about two weeks.
