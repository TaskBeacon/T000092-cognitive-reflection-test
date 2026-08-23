# Cognitive Reflection Test Logic Audit

This audit was derived from the selected literature before task code was written. The canonical protocol is Frederick's three-item CRT; the Chinese stimuli preserve the numerical relations and answer semantics while translating the surface wording.

## 1. Paradigm Intent

- Task: Cognitive Reflection Test (classic three-item form).
- Primary construct: propensity to override an attractive intuitive response with reflective reasoning.
- Manipulated factors: none. `classic_crt` is the single baseline condition; `bat_ball`, `widgets`, and `lily_pads` are fixed item identities rather than experimental conditions.
- Dependent measures: item correctness, intuitive-error count, other-error count, response time, timeout count, and total correct score from 0 to 3.
- Key citations: Frederick (2005; W2161080627) for the canonical items and scoring; Bialek and Pennycook (2017; W2747940070) for exposure/construct evidence; Reed et al. (2020; W3030282696), eLife Table 7, for a computerized, open-ended, structurally equivalent three-item implementation.

## 2. Block/Trial Workflow

### Block Structure

- Total blocks: 1.
- Trials per block: 3.
- Randomization/counterbalancing: the three unique item labels are shuffled without replacement using the task/block seed and scheduled once each.
- Condition weight policy: `task.condition_weights: null`; weighting is not used because the task has one baseline condition.
- Condition generation method: `build_crt_item_order(...)` shuffles `task.item_ids` without replacement, then `BlockUnit.add_condition(...)` passes each scalar item label to `run_trial.py`. A focused item scheduler is necessary because built-in random label generation samples with replacement and cannot guarantee all three fixed items exactly once.
- Runtime-generated trial values: none. Question text and answer keys are config-defined and selected deterministically from the scheduled label.

### Trial State Machine

1. `question_response`
   - Onset trigger: item-specific (`bat_ball_onset`, `widgets_onset`, or `lily_pads_onset`).
   - Stimuli shown: the translated word problem, a blank numeric entry box, and a short submit instruction.
   - Valid keys: `return` submits the textbox contents.
   - Timeout behavior: after the inferred 180-second safety ceiling, record `timeout`; show no correctness feedback.
   - Next state: next scheduled item, or completion screen after the third item.

## 3. Condition Semantics

- Condition ID: `classic_crt`.
  - Participant-facing meaning: the baseline three-item CRT; this internal condition token is not shown.
  - Concrete stimulus realization: one config-defined item from `task.item_ids` per trial.
  - Outcome rules: each item is independently categorized and contributes at most one point.

For each item identity scheduled within `classic_crt`:

- Item ID: `bat_ball`.
  - Participant-facing meaning: bat-and-ball price relation; translated into Chinese while retaining US-dollar values.
  - Concrete stimulus realization: black Chinese text on white background, numeric textbox, unit label `美元`.
  - Outcome rules: `0.05` is correct; `0.10` is the canonical intuitive response; all other submitted values are `other`.
- Item ID: `widgets`.
  - Participant-facing meaning: machines producing widgets at a constant parallel rate.
  - Concrete stimulus realization: black Chinese text on white background, numeric textbox, unit label `分钟`.
  - Outcome rules: `5` is correct; `100` is the canonical intuitive response; all other submitted values are `other`.
- Item ID: `lily_pads`.
  - Participant-facing meaning: exponentially doubling lily-pad coverage.
  - Concrete stimulus realization: black Chinese text on white background, numeric textbox, unit label `天`.
  - Outcome rules: `47` is correct; `24` is the canonical intuitive response; all other submitted values are `other`.
- Participant-facing text source: `config/*.yaml` stimulus definitions; answer semantics are in `task.answer_key`.
- Auditability: condition labels never appear on screen; each label maps to one named stimulus and one answer-key record.
- Localization strategy: replace config stimulus text and unit labels without editing `src/run_trial.py`; numerical relations and answer keys remain unchanged.

## 4. Response and Scoring Rules

- Response mapping: participants type a number and press Return.
- Response key source: `task.submit_key` in config.
- Missing-response policy: no Return before the safety ceiling is `timeout`; Return with blank/unparseable text is `other`.
- Correctness logic: Unicode-normalize and parse the first numeric value; compare it to the config-defined correct and intuitive values using exact decimal semantics.
- Reward/penalty updates: none.
- Running metrics: no participant-visible trial feedback. After all three items, save total correct, intuitive, other, timeout counts, and mean response time; the completion screen does not reveal answers.

## 5. Stimulus Layout Plan

- Screen name: `instruction`.
  - Stimulus IDs shown together: `instruction_text`.
  - Layout anchors: centered at `[0, 0]`.
  - Size/spacing: height 30 px, wrap width 1040 px.
  - Readability/overlap checks: one text object only; QA screenshot required.
  - Rationale: compact overview without exposing answers or intuitive lures.
- Screen name: `question_response`.
  - Stimulus IDs shown together: one question stimulus, `response_entry`, item-specific unit label, and `submit_hint`.
  - Layout anchors: question `[0, 125]`; textbox `[-70, -80]`; unit label `[270, -80]`; hint `[0, -205]`.
  - Size/spacing: question height 34 px and wrap width 1040 px; textbox 520x78 px; unit label height 30 px; hint height 24 px.
  - Readability/overlap checks: question bottom remains above textbox; unit label is outside the textbox; hint is separated below. QA and plot review must confirm no overlap at 1280x720.
  - Rationale: isolates the word problem from the numeric response affordance while keeping the required unit visible.
- Screen name: `good_bye`.
  - Stimulus IDs shown together: `good_bye_text`.
  - Layout anchors: centered at `[0, 0]`.
  - Size/spacing: height 32 px, wrap width 1000 px.
  - Readability/overlap checks: one text object only.
  - Rationale: confirms completion without disclosing item solutions.

## 6. Trigger Plan

| Event | Code | Semantics |
|---|---:|---|
| `exp_onset` | 1 | Experiment begins |
| `exp_end` | 2 | Experiment ends |
| `block_onset` | 3 | CRT item block begins |
| `block_end` | 4 | CRT item block ends |
| `bat_ball_onset` | 11 | Bat-and-ball question appears |
| `widgets_onset` | 12 | Machines/widgets question appears |
| `lily_pads_onset` | 13 | Lily-pad question appears |
| `response_submit` | 51 | Return submits an answer |
| `response_timeout` | 59 | Safety ceiling elapsed |
| `good_bye_onset` | 60 | Completion screen appears |

## 7. Architecture Decisions (Auditability)

- `main.py` runtime flow style: one simple mode-aware flow for config, instruction, one generated block, summary persistence, and completion.
- `utils.py` used: yes.
- Exact purpose: deterministic without-replacement item ordering plus pure response normalization/classification and session summarization; it does not own trial identity, timing, triggers, or persistence.
- Custom controller used: no; the classic CRT has no adaptive policy.
- Legacy/backward-compatibility fallback logic required: no.

## 8. Inference Log

- Decision: randomize the order of the three unique items.
  - Why inference was required: Frederick (2005) specifies the item set but does not impose a computerized order.
  - Citation-supported rationale: use of the same three-item set across repeated administrations is supported by Bialek and Pennycook (2017); seed-controlled randomization avoids a hidden fixed-order dependency.
- Decision: impose a 180-second per-item safety ceiling.
  - Why inference was required: the original survey-style CRT is effectively self-paced, while PsyFlow's response primitive requires a finite duration.
  - Citation-supported rationale: this ceiling is intentionally non-speeded and is not interpreted as a protocol deadline; timeout is recorded separately.
- Decision: present a Chinese semantic translation.
  - Why inference was required: the default TaskBeacon language requested by task-build is Chinese, while the canonical source is English.
  - Citation-supported rationale: all quantities, relations, correct answers, and intuitive lures are preserved exactly; this is an adapted surface form, not a new item.

## Contract Note

- All participant-facing labels, instructions, questions, units, and completion copy are config-defined.
- `src/run_trial.py` contains no language-specific participant wording.
