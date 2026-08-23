# Stimulus Mapping

## Mapping Table

| Condition | Stage/Phase | Stimulus IDs | Participant-Facing Content | Source Paper ID | Evidence (quote/figure/table) | Implementation Mode | Asset References | Notes |
|---|---|---|---|---|---|---|---|---|
| `classic_crt` | `question_response` | `question_*`, `response_entry`, `unit_*`, `submit_hint` | One of the three classic CRT items in seeded order. | `W2161080627` | Frederick (2005), pp. 26-27, defines the single three-item CRT measure. | `psychopy_builtin` | `none` | Baseline condition row required by the TAPS condition contract. |
| `bat_ball` | `question_response` | `question_bat_ball`, `response_entry`, `unit_bat_ball`, `submit_hint` | Chinese semantic translation of the bat-and-ball price problem, a blank numeric field, and the unit 美元. | `W2161080627` | Frederick (2005), p. 27, first canonical CRT item and its fixed quantities. | `psychopy_builtin` | `none` | Correct and intuitive values remain 0.05 and 0.10. |
| `widgets` | `question_response` | `question_widgets`, `response_entry`, `unit_widgets`, `submit_hint` | Chinese semantic translation of the machines/widgets parallel-rate problem, a blank numeric field, and the unit 分钟. | `W2161080627` | Frederick (2005), p. 27, second canonical CRT item and its fixed quantities. | `psychopy_builtin` | `none` | Correct and intuitive values remain 5 and 100. |
| `lily_pads` | `question_response` | `question_lily_pads`, `response_entry`, `unit_lily_pads`, `submit_hint` | Chinese semantic translation of the doubling lily-pad coverage problem, a blank numeric field, and the unit 天. | `W2161080627` | Frederick (2005), p. 27, third canonical CRT item and its fixed quantities. | `psychopy_builtin` | `none` | Correct and intuitive values remain 47 and 24. |
| `all` | `instruction` | `instruction_text` | Chinese instructions to answer independently, type numbers only, avoid calculators/search, and submit with Return. | `W2161080627`, `W3030282696` | Frederick (2005) defines the brief test; Reed et al. (2020), Table 7 documents open-ended item presentation. | `psychopy_builtin` | `none` | Does not reveal solutions or condition tokens. |
| `all` | `completion` | `good_bye_text` | Neutral completion and thanks message. | `W2161080627` | The canonical survey administration provides no itemwise correctness feedback. | `psychopy_builtin` | `none` | No answers or score are disclosed. |

Accepted implementation mode: `psychopy_builtin`. The task uses only text and textbox primitives and requires no external media assets.
