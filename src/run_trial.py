from __future__ import annotations

from typing import Any

from psyflow import StimUnit, next_trial_id, set_trial_context

from .utils import classify_response, parse_numeric_response


def run_trial(
    win,
    kb,
    settings,
    condition,
    stim_bank,
    trigger_runtime,
    block_id=None,
    block_idx=None,
):
    """Present one canonical CRT item and record its open numeric response."""

    condition_id = str(condition).strip()
    answer_key = dict(settings.answer_key)
    if condition_id not in answer_key:
        raise ValueError(f"Unsupported CRT condition: {condition_id}")

    answer_spec = dict(answer_key[condition_id])
    question_stim_id = f"question_{condition_id}"
    unit_stim_id = f"unit_{condition_id}"
    trial_id = int(next_trial_id())
    block_id_value = str(block_id or "crt_items")
    block_idx_value = int(block_idx or 0)
    submit_key = str(settings.submit_key).strip().lower() or "return"
    response_window = float(settings.response_window_s)

    response_box = stim_bank.rebuild("response_entry", update_cache=False, text="", editable=True)
    response_box.hasFocus = True
    response_unit = StimUnit("question_response", win, kb, runtime=trigger_runtime)
    response_unit.add_stim(stim_bank.get(question_stim_id))
    response_unit.add_stim(response_box)
    response_unit.add_stim(stim_bank.get(unit_stim_id))
    response_unit.add_stim(stim_bank.get("submit_hint"))

    task_factors = {
        "item_id": condition_id,
        "correct_value": answer_spec["correct"],
        "intuitive_value": answer_spec["intuitive"],
        "block_idx": block_idx_value,
    }
    set_trial_context(
        response_unit,
        trial_id=trial_id,
        phase="question_response",
        deadline_s=response_window,
        valid_keys=[submit_key],
        block_id=block_id_value,
        condition_id=condition_id,
        task_factors=task_factors,
        stim_id=f"{question_stim_id}+response_entry+{unit_stim_id}+submit_hint",
        stim_features={"item_id": condition_id, "response_mode": "open_numeric"},
    )
    trial_data: dict[str, Any] = {
        "trial_id": trial_id,
        "block_id": block_id_value,
        "block_idx": block_idx_value,
        "condition": condition_id,
        "condition_id": condition_id,
        "correct_value": answer_spec["correct"],
        "intuitive_value": answer_spec["intuitive"],
    }
    response_unit.capture_response(
        keys=[submit_key],
        duration=response_window,
        onset_trigger=settings.triggers.get(f"{condition_id}_onset"),
        response_trigger={submit_key: settings.triggers.get("response_submit")},
        timeout_trigger=settings.triggers.get("response_timeout"),
    ).to_dict(trial_data)
    response_box.editable = False

    response_key = str(response_unit.get_state("response", "") or "")
    response_text = str(response_box.getText() or "")
    response_rt = response_unit.get_state("rt", None)
    timed_out = not bool(response_key)
    response_category = classify_response(
        response_text,
        correct_value=answer_spec["correct"],
        intuitive_value=answer_spec["intuitive"],
        timed_out=timed_out,
    )
    parsed_response = parse_numeric_response(response_text)
    trial_data.update(
        {
            "response_key": response_key,
            "response_text": response_text,
            "response_value": float(parsed_response) if parsed_response is not None else None,
            "response_rt": float(response_rt) if isinstance(response_rt, (int, float)) else None,
            "response_category": response_category,
            "response_correct": response_category == "correct",
            "timed_out": timed_out,
        }
    )
    return trial_data
