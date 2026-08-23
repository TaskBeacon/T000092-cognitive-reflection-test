# CHANGELOG

## [v0.1.0] - 2026-08-23

### Added

- Implemented the classic Frederick three-item Cognitive Reflection Test as a one-block PsyFlow task.
- Added Chinese semantic translations that preserve every canonical quantity, correct answer, and intuitive lure.
- Added open numeric textbox responses, decimal-normalized scoring, separate intuitive/other/timeout categories, and a 0–3 summary score.
- Added seeded item-order randomization with no itemwise correctness feedback.
- Added QA, scripted simulation, sampler simulation, literature audit, stimulus mapping, and unit tests.

### Changed

- Shortened smoke profiles to two trials while retaining the full canonical condition set in each profile.

### Fixed

- Kept intuitive lure errors distinct from unparseable or atypical responses in reduced data.
