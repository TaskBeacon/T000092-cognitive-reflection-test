import pytest

from src.utils import build_crt_item_order, classify_response, parse_numeric_response, participant_seed, summarize_crt_trials


def test_subject_schedule_matches_browser():
    items = ["bat_ball", "widgets", "lily_pads"]
    assert participant_seed(999) == 56601
    assert participant_seed("sim092") == 3392617234
    assert build_crt_item_order(items, n_items=3, seed=participant_seed(999)) == items
    assert build_crt_item_order(items, n_items=2, seed=participant_seed("sim092")) == ["lily_pads", "widgets"]


def test_duplicate_items_rejected():
    with pytest.raises(ValueError, match="Duplicate"):
        build_crt_item_order(["widgets", " widgets "], n_items=2, seed=1)


def test_ambiguous_input_is_not_a_correct_response():
    assert parse_numeric_response(0) == 0
    for value in ["", "5 or 100", "5/1", "5%", "5,000", "5..", "5.00000000000000001"]:
        assert parse_numeric_response(value) is None
        assert classify_response(value, correct_value=5, intuitive_value=100) == "other"


def test_item_order_is_deterministic_and_without_replacement():
    item_ids = ["bat_ball", "widgets", "lily_pads"]
    assert build_crt_item_order(item_ids, n_items=3, seed=92) == build_crt_item_order(
        item_ids, n_items=3, seed=92
    )
    assert sorted(build_crt_item_order(item_ids, n_items=3, seed=92)) == sorted(item_ids)


def test_parse_numeric_response_accepts_fullwidth_and_units():
    assert str(parse_numeric_response("０．０５ 美元")) == "0.05"
    assert str(parse_numeric_response("答案是 47 天")) == "47"


def test_classify_response_distinguishes_correct_and_intuitive():
    assert classify_response(".05", correct_value=0.05, intuitive_value=0.1) == "correct"
    assert classify_response("0.10", correct_value=0.05, intuitive_value=0.1) == "intuitive"
    assert classify_response("0.08", correct_value=0.05, intuitive_value=0.1) == "other"
    assert classify_response("0.05", correct_value=0.05, intuitive_value=0.1, timed_out=True) == "timeout"


def test_summary_preserves_canonical_score():
    summary = summarize_crt_trials(
        [
            {"response_category": "correct", "response_rt": 3.0},
            {"response_category": "intuitive", "response_rt": 2.0},
            {"response_category": "timeout", "response_rt": None},
        ]
    )
    assert summary["correct_count"] == 1
    assert summary["intuitive_count"] == 1
    assert summary["timeout_count"] == 1
    assert summary["mean_response_time_s"] == 2.5
