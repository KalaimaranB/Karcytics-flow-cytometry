"""Karcytics Flow Cytometry — Academy Courses.

Step conventions:
  InfoStep           — teaches a concept; user clicks Next → to continue.
  InteractionStep    — user must click/interact with a named widget to auto-advance.
  VerificationStep   — auto-polls a validator every ~2 s and advances automatically.
                       Set allow_interaction=True only if the user also needs to freely
                       interact with the UI before clicking the manual 'Check ✓' button.

Spotlight convention:
  target_widget_name  — single objectName for InteractionStep highlight.
  target_widget_names — list of objectNames for multi-target InfoStep spotlights.
"""

from .course1 import course_1_fundamentals
from .course2 import course_2_compensation
from .course3 import course_3_gating
from .course4 import course_4_analysis
from .course5 import course_5_sample_lens
from .course6 import course_6_reporting
from .course_second_opinions import course_second_opinions
from .course_surveys import add_end_survey, add_start_survey

# A course edition (e.g. MICB 323) adds its survey steps; everyone else gets the courses as is.
add_start_survey(course_1_fundamentals)
add_end_survey(course_3_gating)

# Every flow course, in the order a learner takes them.
COURSES = (
    course_1_fundamentals,
    course_2_compensation,
    course_3_gating,
    course_4_analysis,
    course_5_sample_lens,
    course_second_opinions,
    course_6_reporting,
)

__all__ = [
    "COURSES",
    "course_1_fundamentals",
    "course_2_compensation",
    "course_3_gating",
    "course_4_analysis",
    "course_5_sample_lens",
    "course_6_reporting",
    "course_second_opinions",
]
