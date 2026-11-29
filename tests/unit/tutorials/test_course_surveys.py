"""Course surveys: only a course edition with survey links gets the extra steps."""

from __future__ import annotations

import copy

import pytest

from karcytics_plugins.flow_cytometry.tutorials import course_surveys as cs
from karcytics_plugins.flow_cytometry.tutorials.course1 import course_1_fundamentals
from karcytics_plugins.flow_cytometry.tutorials.course3 import course_3_gating


@pytest.fixture
def links(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(
        cs.SURVEYS,
        "micb323",
        {"start": "https://example.org/pre", "end": "https://example.org/post"},
    )


def test_no_course_no_steps() -> None:
    c1, c3 = copy.deepcopy(course_1_fundamentals), copy.deepcopy(course_3_gating)
    cs.add_start_survey(c1, course="")
    cs.add_end_survey(c3, course="")
    assert c1.steps[0].id == course_1_fundamentals.steps[0].id
    assert len(c3.steps) == len(course_3_gating.steps)


def test_surveys_open_course_1_and_close_course_3(links: None) -> None:
    c1, c3 = copy.deepcopy(course_1_fundamentals), copy.deepcopy(course_3_gating)
    cs.add_start_survey(c1, course="micb323")
    cs.add_end_survey(c3, course="micb323")
    cs.add_start_survey(c1, course="micb323")  # repeat is a no-op
    assert c1.steps[0].id == "survey_start" and "https://example.org/pre" in c1.steps[0].text
    assert c1.get_main_path()[:2] == ["survey_start", course_1_fundamentals.steps[0].id]
    assert c3.get_main_path()[-1] == "survey_end"
    assert "https://example.org/post" in c3.steps[-1].text
    assert c3.steps[-1].next_step_id is None  # still the course's end
    assert "<img" in c1.steps[0].text and "micb323&#95;survey&#95;start.png" in c1.steps[0].text


def test_real_micb323_links_and_qr_codes_ship() -> None:
    for point in ("start", "end"):
        assert cs.survey_url(point, "micb323").startswith("https://ubc.ca1.qualtrics.com/")
        assert (cs.ASSETS / f"micb323_survey_{point}.png").is_file()


def test_missing_link_leaves_that_step_out(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(cs.SURVEYS, "micb323", {"start": "https://example.org/pre", "end": ""})
    c3 = copy.deepcopy(course_3_gating)
    cs.add_end_survey(c3, course="micb323")
    assert c3.steps[-1].id != "survey_end"
