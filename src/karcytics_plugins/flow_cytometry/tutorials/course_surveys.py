"""Course surveys: extra Academy steps that link to a course's survey (e.g. UBC MICB 323).

A course edition of Karcytics names its course in ``KARCYTICS_COURSE`` (the Hub's
``karcytics/core/course.py``; the module process inherits it). When that course has survey links
here, Course 1 opens with its "before" survey and Course 3 ends with its "after" survey. Anyone
else, and any course without links, sees the courses unchanged.

To add or change a survey, edit ``SURVEYS``. An empty link leaves that step out.
"""

from __future__ import annotations

import os

from karcytics_sdk.plugin.tutorial_models import Course, InfoStep

COURSE_ENV = "KARCYTICS_COURSE"

# course id -> {"start": survey at the start of Course 1, "end": survey at the end of Course 3}
SURVEYS: dict[str, dict[str, str]] = {
    "micb323": {
        "start": "",  # TODO: the MICB 323 pre-course survey link
        "end": "",  # TODO: the MICB 323 post-course survey link
    },
}

COURSE_NAMES = {"micb323": "MICB 323"}


def survey_url(point: str, course: str | None = None) -> str:
    """The survey link for ``point`` ("start" or "end") in this course, or ""."""
    course = course if course is not None else os.environ.get(COURSE_ENV, "")
    return SURVEYS.get(course, {}).get(point, "")


def _name(course: str) -> str:
    return COURSE_NAMES.get(course, course.upper())


def add_start_survey(c: Course, course: str | None = None) -> None:
    """Put the course's "before" survey in front of ``c``'s first step."""
    course = course if course is not None else os.environ.get(COURSE_ENV, "")
    url = survey_url("start", course)
    if not url or not c.steps or c.steps[0].id == "survey_start":
        return
    c.steps.insert(
        0,
        InfoStep(
            id="survey_start",
            text=(
                f"Before we begin 📝<br><br>Your {_name(course)} instructors would like to "
                "hear from you before you start. The short survey opens in your browser: "
                f"[open the survey]({url}).<br><br>Come back here and click Next when you're done."
            ),
            cyto_emotion="happy",
            next_step_id=c.steps[0].id,
        ),
    )


def add_end_survey(c: Course, course: str | None = None) -> None:
    """Add the course's "after" survey as ``c``'s final step (after its last step)."""
    course = course if course is not None else os.environ.get(COURSE_ENV, "")
    url = survey_url("end", course)
    if not url or not c.steps or c.steps[-1].id == "survey_end":
        return
    c.steps[-1].next_step_id = "survey_end"
    c.steps.append(
        InfoStep(
            id="survey_end",
            text=(
                f"One last thing 📝<br><br>Your {_name(course)} instructors would like to know "
                "how it went. The short survey opens in your browser: "
                f"[open the survey]({url}).<br><br>Click Next to finish the course."
            ),
            cyto_emotion="happy",
        ),
    )
