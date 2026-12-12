# Contributing to Road Rakshak

1. Open an issue describing the use case, hardware, data source and acceptance test.
2. Keep changes modular; use the common event contract in `contracts/event.schema.json`.
3. Do not include real number plates, faces, phone numbers, precise personal journeys, credentials or private CCTV footage in commits/issues.
4. Add tests for API or event-schema changes. Report model metrics by site, camera, light and weather.
5. Keep enforcement, emergency dispatch and signal-control adapters mocked unless written authority approval exists.
6. Run backend tests with `cd backend && pytest -q`.
7. Update documentation with limitations, data provenance and safety implications.

All contributions must preserve the project's safety rules: local warnings, human enforcement review, safe signal fallback, no engine shutdown while moving, and no unauthorised government integration.
