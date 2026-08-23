# Parameter Mapping

## Mapping Table

| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---|---|---|---|---|
| `total_blocks` | `task.total_blocks` | `1` | `W2161080627` | Frederick (2005), p. 26 describes the CRT as one short three-question test. | `direct` | One survey-style block. |
| `total_trials` | `task.total_trials` | `3` | `W2161080627` | Frederick (2005), p. 26 and the item list define exactly three canonical questions. | `direct` | Each item appears once. |
| `conditions` | `task.conditions` | `classic_crt` | `W2161080627` | Frederick (2005) defines one baseline CRT measure rather than multiple experimental conditions. | `direct` | Internal token only; never shown to participants. |
| `item_ids` | `task.item_ids` | `bat_ball, widgets, lily_pads` | `W2161080627` | Frederick (2005), p. 27 lists the bat-and-ball, widgets, and lily-pad items. | `direct` | Fixed item identities scheduled once each in the human profile. |
| `order` | `src.utils.build_crt_item_order` | `seeded shuffle without replacement` | `W2747940070` | Bialek and Pennycook (2017) administer the same CRT item set across sessions; no theoretically privileged computerized order is specified. | `inferred` | Guarantees each canonical item appears exactly once. |
| `submit_key` | `task.submit_key` | `return` | `W3030282696` | Reed et al. (2020), Table 7 presents the CRT as open-ended written questions. | `adapted` | Return commits typed numeric text in the computerized version. |
| `response_window_s` | `timing.response_window_s` | `180.0` | `W2161080627` | Frederick (2005) presents the CRT as an untimed survey measure and does not specify a trial deadline. | `inferred` | Non-speeded safety ceiling required by the runtime; timeout is analyzed separately. |
| `correct_bat_ball` | `task.answer_key.bat_ball.correct` | `0.05` | `W2161080627` | Frederick (2005), canonical answer key for the bat-and-ball item. | `direct` | Exact decimal comparison after numeric normalization. |
| `intuitive_bat_ball` | `task.answer_key.bat_ball.intuitive` | `0.10` | `W2161080627` | Frederick (2005), canonical impulsive answer for the bat-and-ball item. | `direct` | Retained as a distinct error category. |
| `correct_widgets` | `task.answer_key.widgets.correct` | `5` | `W2161080627` | Frederick (2005), canonical answer key for the machines/widgets item. | `direct` | Unit is minutes. |
| `intuitive_widgets` | `task.answer_key.widgets.intuitive` | `100` | `W2161080627` | Frederick (2005), canonical impulsive answer for the machines/widgets item. | `direct` | Retained as a distinct error category. |
| `correct_lily_pads` | `task.answer_key.lily_pads.correct` | `47` | `W2161080627` | Frederick (2005), canonical answer key for the doubling lily-pad item. | `direct` | Unit is days. |
| `intuitive_lily_pads` | `task.answer_key.lily_pads.intuitive` | `24` | `W2161080627` | Frederick (2005), canonical impulsive answer for the doubling lily-pad item. | `direct` | Retained as a distinct error category. |
| `score_range` | `summary.correct_count` | `0-3` | `W2161080627` | Frederick (2005) groups participants by the number of correct CRT answers. | `direct` | One point per correct item. |
| `language` | `task.language` | `Chinese` | `W2161080627` | The source specifies numerical relations and answers in English, not a required language. | `adapted` | Semantic translation preserves quantities, relations, and lures; all text uses SimHei. |
| `feedback` | `src/run_trial.py` | `none` | `W2161080627` | The canonical CRT is administered as a survey test; itemwise correctness feedback is not part of the protocol. | `direct` | Prevents one item from coaching later responses. |
