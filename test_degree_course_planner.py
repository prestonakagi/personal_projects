import pytest
from tkinter import *
from tkinter import filedialog, messagebox
from unittest.mock import patch, MagicMock

from degree_course_planner import Course, check_pre_requisites, update_passing_course, drag_start, drag_motion

physics_course = Course(
    'PHYS', 
    '2210', 
    'Physics for Scientists and Engineers I', 
    None, 
    ['P1', 'M1'], 
    False, 
    ['Spring', 'Fall'], 
    4, 
    22.50, 
    False, 
    grid_row= 1, 
    grid_column= 13
    )

physics2_course = Course(
    'PHYS', 
    '2220', 
    'Physics for Scientists and Engineers II', 
    None, 
    [physics_course], 
    False, 
    ['Spring'], 
    4, 
    33.50, 
    False, 
    grid_row= 1, 
    grid_column= 10
    )

@pytest.mark.parametrize("course_instance", [physics_course])
def test_update_passing_course(course_instance):
    update_passing_course(course_instance)
    assert course_instance.has_passed is True

# NOTE: pytest, esp. parametrize, does not need test functions to be called to find and run.
"""
'''# 3. Test execution with correct mock path
# NOTE: Replace 'main_file' with your actual module path if it isn't 'main_file.py'
@patch("main_file.messagebox.showwarning")
def test_check_pre_requisites(mock_warning, physics2_course):'''
@pytest.mark.parametrize("course_instance2", [physics2_course])
def test_check_pre_requisites(course_instance2):
    # check first conditional. Test for messagebox.showwarning
    with patch("degree_course_planner.messagebox.showwarning") as mock_warning:
        check_pre_requisites(course_instance2)

        # Assert that showwarning was called once
        mock_warning.assert_called_once()

        # Assert exact arguments passed: (title, message)
        mock_warning.assert_called_once_with(
            "Take Pre-requisite Course", f"Need to take pre-requisite course, {course_instance2.pre_requisites[0].abbreviation_name} {course_instance2.pre_requisites[0].abbreviation_number}, before taking {course_instance2.abbreviation_name} {course_instance2.abbreviation_number}."
        )

# print(f"\n{physics2_course.pre_requisites=}")
# test_check_pre_requisites(physics2_course)
"""

"""
• Return Value Control: widget.winfo_x.return_value = 100 
lets you deterministically test your coordinate math 
without worrying about layout managers or screen resolution.
• Call Verification: .assert_called_once_with(...) verifies 
both that place() and config() were triggered and that the 
exact calculated coordinates were passed.

In standard Tkinter, widget.config() only accepts valid Tk 
configuration options (like text, bg, width). Passing custom 
keyword arguments like grid_column or grid_row to a real 
Tkinter widget's .config() will raise a 
_tkinter.TclError: unknown option "-grid_column".
If widget_variable is a custom widget subclass that overrides 
.config() to accept those arguments, your test above will 
work as-is. If it's a standard Tkinter widget 
(like tk.Label or tk.Button), consider storing those values 
as standard Python attributes instead 
(e.g., widget_variable.grid_column = x).
"""

@pytest.fixture
def mock_event():
    """Creates a fake Tkinter event with a mocked widget."""
    event = MagicMock()
    event.widget = MagicMock()
    return event


def test_drag_start(mock_event):
    # Arrange: simulate clicking at (15, 25) inside the widget
    mock_event.x = 15
    mock_event.y = 25

    # Act
    drag_start(mock_event)

    # Assert: start coordinates are saved onto the widget
    assert mock_event.widget.startX == 15
    assert mock_event.widget.startY == 25


def test_drag_motion(mock_event):
    # Arrange: set current widget position, initial click offset, and new mouse coords
    widget = mock_event.widget
    widget.winfo_x.return_value = 100
    widget.winfo_y.return_value = 200
    widget.startX = 10
    widget.startY = 20

    mock_event.x = 35
    mock_event.y = 50

    # Act
    drag_motion(mock_event)

    # Assert:
    # Expected x = 100 - 10 + 35 = 125
    # Expected y = 200 - 20 + 50 = 230
    widget.place.assert_called_once_with(x=125, y=230)
    widget.config.assert_called_once_with(grid_column=125, grid_row=230)
