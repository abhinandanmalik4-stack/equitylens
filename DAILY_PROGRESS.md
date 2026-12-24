# EquityLens — Daily Progress

## 2026-10-03

### Completed
- Defined the stock research dashboard and company chatbot idea.
- Created a dedicated local project workspace.
- Connected GitHub and created a private repository.

### Learned
- Project chats provide a shared workspace for related development work.
- Git commits will record meaningful project changes.

### Next steps
- Choose the initial stock exchange and data source.
- Plan the architecture before implementing the website.

### Blockers
- None for project planning.

<!-- Add entries for actual work completed. -->

## 2026-10-05

### Completed
- Reviewed the repository status and brought this progress log up to date.
- Recorded the documentation improvements completed on October 3: expanded the README with the project purpose, planned features, proposed scope, and implementation status.
- Recorded the updated GitHub About description outlining price exploration, company research with cited sources, and evaluated machine learning forecasts.
- Confirmed the existing repository remains private and uses the main branch.

### Project notes
- Application implementation has not started.
- Technology choices, the stock exchange, and the data provider remain undecided.
- The local workspace has not yet been synchronized with the remote repository.
- The progress-entry script is manual; no automatic daily update has been configured.

### Next steps
- Choose the initial exchange and stock coverage.
- Evaluate data providers for historical coverage, cost, and display rights.
- Synchronize the local workspace with the existing repository before implementation.
- Agree on the first development milestone.

### Blockers
- No blocker for documentation; application development is awaiting scope decisions.

## 2026-10-12

### Project update
Reviewed the README, project brief, and progress log. EquityLens remains in the planning stage; no application implementation is recorded in these documents. The proposed features include stock search and a watchlist, historical price charts, company answers with cited sources, and evaluated forecasts with uncertainty.

### Completed
- Reviewed the existing project documentation and confirmed the GitHub repository remains private with main as its default branch.
- Added this status update to the progress log.

### Next steps
- Select the initial stock exchange and data provider.
- Finalize the first implementation milestone and architecture.
- Synchronize the local project workspace with the existing GitHub repository before development.

### Blockers
- Exchange, data provider, and final technology choices are still pending.

## 2026-10-26

### Completed
- Cloned the existing private repository into E:\gpt\equitylens and verified main tracks origin/main.
- Recorded the user's Python-first Streamlit direction and Indian-stocks-first scope, with US support deferred.
- Prepared an eight-week roadmap with daily tasks, learning goals, outputs and milestone completion checks, plus a visual overview.
- Saved important project conversation context, decisions, pending choices and a start-here index.
- Updated README and the project brief to match the current direction.

### Learning plan
- Begin with Python environments, Git and Streamlit; then data handling, charts, storage, forecasting evaluation, retrieval and deployment.
- These are learning objectives, not a claim that the user has mastered them.

### Next steps
- Start Week 1: set up the environment and run a minimal Streamlit page with labelled sample data.
- Choose the real historical data provider after comparing coverage, cost and display rights.

### Limitations
- No application features, trained models, real-data integration or deployment are implemented yet.
- This documentation save does not itself commit or push files to GitHub.

### Implementation milestone - later on October 26
- Set up an isolated Python 3.13 environment and recorded tested dependencies.
- Added ten Indian demo company identities with exchange/currency metadata and search.
- Implemented a provider contract, reproducible synthetic OHLCV and validation with explicit provenance.
- Added previous-close changes, selected-range returns and date-aligned normalized comparisons.
- Implemented a persistent local SQLite watchlist with duplicate protection and proper connection cleanup.
- Built Plotly line/candlestick, volume and comparison figures and a native Streamlit dashboard with labelled CSV export.
- Added a GitHub Actions workflow for Python checks on Windows and Linux.
- Completed 19 local tests, including Streamlit app interactions, and pip dependency checks successfully.
- Recorded the first development batch in 10 logical commits, including this implementation guide/progress update.

### Current limits and next action
- Prices/volumes are invented fixtures ending 2026-10-23; they are not market observations and do not refresh.
- No real provider, forecast, research chatbot, authentication or deployment is configured.
- Local tests are headless; browser appearance/gestures and remote CI results remain separate checks.
- Run the guided walkthrough with the student, then compare data providers and select a licensed historical source.

## 2026-10-27

### Completed
- Hardened OHLCV schema/provenance checks and rejected boolean market values and numeric dates.
- Added bounded CSV imports with company/currency checks, source/adjustment declarations and enforced demo markers.
- Added source-preserving exports, dataset fingerprints and spreadsheet-safe metadata.
- Added inclusive calendar windows, historical observation-interval returns and close-based drawdown.
- Repaired watchlist access after unmatched search and exposed removal of unavailable entries.
- Added offline file inspection, source-aware dashboard upload mode, date controls and historical statistics.
- Added an invented CSV example, usage guide and official-source review of historical-data access routes.
- Prepared today's 10 logical commits including this guide/progress update.

### Validation
- 36 local tests pass, including import/export boundaries, company-scoped upload state, invalid replacements, and one-row/empty date windows.
- Headless AppTest mocks only the file picker; browser file selection/layout remain separate checks.
- No real market observations, model results or AI answers were fabricated; no purchase or deployment was made.

### Next steps and limits
- Review the app/import workflow with the student, then confirm the initial exchange and permissible historical source.
- Built-in observations remain synthetic and uploaded histories unverified. No direct provider, forecasts or cited research chatbot are connected.
- Remote CI outcomes require separate verification.

## 2026-10-28

### Completed
- Reviewed the existing private repository, current implementation and pending learning/data-source decisions.
- Fixed numeric boundary handling: valid finite prices no longer produce infinite displayed returns, and large unchanged prices normalize correctly.
- Hardened instrument identity and provider metadata validation, rejecting malformed records with controlled errors.
- Added regression checks for numeric overflow, identity separators/control characters, invalid currency/country codes and missing/mistyped provenance.
- Recorded the focused maintenance batch in three logical commits including this documentation update. The daily aspiration of ten was not filled with artificial changes; next major implementation remains gated on the student review and provider choice.

### Validation
- All 41 local automated tests passed; pip check reported no dependency conflicts.
- Remote status lookup returned no status entries and does not establish a successful CI run. Rendered-browser behavior remains unverified.

### Next steps
- Review the running demo/CSV workflow together and explain the data path.
- Confirm an initial Indian exchange and permitted historical-data source using docs/DATA_PROVIDER_REVIEW.md.
- No real provider, model, chatbot, paid account or deployment was introduced.

## 2026-10-29

### Completed
- Fetched the existing private repository; main was clean and no current-day commits were present before this work.
- Hardened CSV import arguments: incorrect file, instrument, provenance and demo-flag types now produce controlled validation errors before parsing.
- Added regression checks for the observation limit and inconsistent/unknown demo markers; documented the Python import contract.
- Kept the fix, related tests and documentation in one coherent commit. Today's count is one, nine below the aspiration of ten; no filler was created.

### Validation and next steps
- All 44 local automated tests passed with temporary-file access; the restricted test attempt stalled and was stopped. Dependency checking found no broken requirements; whitespace checks passed.
- Remote CI and rendered-browser interaction remain unverified.
- Next: walk through the demo/CSV workflow with the student, then confirm an Indian exchange and permitted historical source. No provider, model, chatbot or deployment was added today.

## 2026-10-30

### Completed
- Fetched the existing private repository and confirmed a clean main branch with no current-day commits before this work.
- Prepared a 20-30 minute foundation worksheet with worked answers based only on the existing six-row invented CSV, preserving the student's guided-learning pace.
- Included calculations, calendar-window behavior, provenance interpretation, a controlled invalid-row experiment and an explain-it-back checkpoint; linked it from the start and run guides.
- Kept the worksheet, links and handover in one meaningful commit: one of the aspirational ten, with nine not filled by artificial changes.

### Validation and next steps
- Executed calculations against current modules and the offline inspector on the invented example; verified the worksheet's row count, dates, previous/full/window changes, drawdowns and empty-window behavior. Documentation links and whitespace were checked.
- No application code changed; the full-suite result remains 44 passing tests on October 29, not a claim of a new full test run today. Browser behavior and remote CI remain unverified.
- The student walkthrough and exchange/permitted-source choice are still pending. No real prices, model results, chatbot, purchase or deployment were introduced.

## 2026-11-02

### Completed
- Reviewed the existing private repository and current learning requests; main was clean and no current-day commits were present after fetching.
- Investigated the reported missing-equitylens import: the local .venv can import the project. A different launch environment is a likely cause, not a confirmed inspection of the failed process.
- Added a launcher that explicitly chooses the checkout's environment, checks package origin/dependencies, pins the working directory and local address, supports check-only mode, and reports missing setup without automatically installing anything.
- Added VS Code run/check tasks and workspace interpreter defaults with setup instructions.
- Saved a first beginner lesson on imports, function calls, return values and environment paths, tied to the actual search code and reported error; linked it from the start/run guides.
- Recorded the work as three coherent commits, seven below the requested ten. Did not add empty or artificial commits. The local chat transcript and unrelated coursework were excluded.

### Validation and next steps
- All 50 local automated tests passed; pip check reported no broken requirements. The actual launcher check, beginner search command, VS Code JSON/Windows paths and documentation links were checked. No new live server was started during validation.
- New VS Code task interaction and remote CI outcomes remain unverified. User screenshots already show an earlier dashboard rendering; broader browser interactions are still a separate check.
- Next: try the named run task and work through the small import/search lesson together. Provider choice, real data, evaluated forecasts and cited research remain future milestones.

## 2026-11-03

### Completed
- Read the project state, learning context and roadmap; fetched origin and confirmed a clean main branch with no current-day commits before this work.
- Reproduced a launcher defect: optimized Python removed the assert that rejected packages from another checkout, incorrectly allowing the check to pass.
- Replaced the assertion with an explicit conditional failure and checked the package location before importing the dashboard dependencies.
- Added a subprocess regression covering matching and mismatching package locations in normal, -O and -OO modes. Lightweight dependency stubs isolate this check; the actual installed environment was checked separately.
- Kept the related fix, regression and handover in one commit: one of the ten-commit aspiration, nine short without filler. No unrelated files or local chat transcript were staged.

### Validation and next steps
- All 51 local automated tests passed; pip check found no broken requirements and the actual launcher --check passed. Whitespace checks passed. No new server, model, data provider or deployment was started.
- Live VS Code task interaction and remote CI remain separate unverified checks.
- Continue the small import/search lesson with the student, then confirm the initial exchange and permissible historical source.

## 2026-11-05

- Reproduced a price validation defect where a closing price with an imaginary component passed the checks. Added an explicit rejection of complex prices and volumes at the shared data boundary.
- All 52 local tests passed, including the new regression. The whitespace check passed.
- Recorded one focused commit, nine short of the daily target. Next is the beginner search walkthrough and historical source selection.

## 2026-11-06

- Reproduced a validation defect where a date in the volume column became a large integer. The shared history validator now rejects date and duration columns used as prices or volume.
- All 53 local tests passed, including the date and duration regression. The whitespace check passed.
- Recorded one focused commit, nine short of the daily target. The search walkthrough and historical source selection are next.

## 2026-11-11

- Reproduced a date validation bug where a NumPy integer in an object-typed column became January 1, 1970. The shared validator now rejects numeric values before converting dates.
- All 54 local tests passed, including the new regression. The whitespace check passed.
- Recorded one focused commit, nine short of the daily target. The beginner search walkthrough and historical source choice are next.

## 2026-11-14

- Fixed a validation gap where numeric conversion could round a fractional or tiny negative volume to a whole number. The validator checks textual and decimal volume values before conversion.
- All 55 local tests passed. The new regression covers fractional and negative input as well as valid scientific notation for a whole number.
- Recorded one focused commit, nine short of the daily target. Next is the beginner search walkthrough and historical source selection.

## 2026-11-15

- Stock search now accepts a full exchange and symbol ID such as `NSE:INFY`. The exact exchange must match, so a symbol on a different exchange cannot open the wrong company.
- All 55 local tests passed. The dashboard test checks the existing name search, a pasted full ID with spaces and lowercase letters, and an ID with the wrong exchange.
- One focused commit, nine short of today's target. Next is the beginner search walkthrough and historical source selection.

## 2026-11-17

- Added a beginner exercise tracing a full stock ID through the existing search function, with an interview question on why the exchange is part of the match.
- Ran both examples in the project's Python and verified that the lowercase NSE ID returns `NSE:INFY` and the BSE ID returns no matches.
- This documentation update is one commit, nine short of today's target. Next is the guided walkthrough and historical source selection.

## 2026-11-20

- Reproduced a calendar-filter bug where NumPy integer zero became a 1970 date and returned an empty window. Numeric and boolean boundaries now raise the explicit-date validation error.
- All 56 local automated tests passed, including regression coverage for NumPy integer, unsigned integer, float and boolean values in either boundary.
- One focused commit, nine short of today's target. Next is the beginner walkthrough and historical source selection.

## 2026-12-02

### Completed
- Checked the existing private repository and confirmed the local main branch is clean and synchronized with origin/main; there were no commits dated today before this maintenance update.
- Updated README, the run-and-learn guide, and the project brief to match the latest recorded validation: 56 local tests passed on November 20.

### Validation and limits
- Cross-checked the test count and implemented-feature summary against this progress log and the existing project documentation.
- Documentation-only change; no tests were run today. The 56-test result is the recorded November 20 run, not a new December 2 run.
- Real market data, forecasts, research answers and deployment remain unimplemented.

## 2026-12-06

### Completed
- Corrected the roadmap's stale current-status note: it showed the initial 19-test foundation even though the latest recorded result is 56 passing tests from November 20.
- Kept the next learning step explicit: review the existing app with the student before selecting a historical data provider.

### Validation and limits
- Cross-checked the 56-test figure against the November 20 entry in this log.
- Documentation-only update; no tests were run today. The roadmap plan itself still dates from October 26.

## 2026-12-18

- Made full instrument IDs accept surrounding spaces and different letter case in lookup and the offline CSV inspector. The exchange must still match.
- Watchlist saves canonical catalogue IDs, so pasted variants share one entry; removal accepts the same variations.
- Updated the CSV guide and project status to explain the change.
- All 58 local automated tests passed, including the new lookup and watchlist checks. One focused commit, nine short of the daily target.

## 2026-12-20

- Reject volumes above the largest safely represented browser integer before converting CSV values, preventing silent loss of whole-share precision in charts.
- Added a boundary regression test and documented the limit. All 59 local tests passed.
- One focused commit, nine short of the daily target. Next: guided review and selection of a licensed historical data provider.

## 2026-12-21

- CSV imports now reject source and adjustment declarations that conflict with the file metadata. The adjustment field accepts the file's own wording.
- Updated the example instructions and regression coverage. All 60 local tests passed.
- One focused commit, nine short of today's target. Next: guided review and selection of a licensed historical data provider.

## 2026-12-22

- Added a beginner lesson explaining the CSV source and adjustment checks, with an example and interview practice.
- Updated the project status to reflect the 60 tests passed on December 21. Documentation only; no new test run.
- One focused commit, nine short of today's target. The next major decision is the historical data source.

## 2026-12-23

- Added a chronological split helper for future forecast experiments, with a beginner explanation. It preserves date order and reserves validation and test observations.
- Added checks for boundaries, independent copies and unsorted input. All 63 local tests passed. One focused commit, nine short of the daily target.

## 2026-12-24

- Reviewed the forecast split helper and documented it in the architecture and project brief. It only prepares chronological partitions; target definition and evaluation results are still pending.
- All 63 local tests passed on December 23 after the helper was added. No code changes or new test run today.
- One focused commit, nine short of today's target.
