import pytest
from models.quiz_result import QuizResult

@pytest.mark.parametrize("total_marks_available",["5","five",True,False])
def test_quiz_result_constructor_invalid_total_marks_available_type(total_marks_available: object) -> None:
    with pytest.raises(TypeError):
        QuizResult(total_marks_available,1) # type: ignore[arg-type]

@pytest.mark.parametrize("total_marks_available",[-5,0])
def test_quiz_result_constructor_invalid_total_marks_available_value(total_marks_available: int) -> None:
    with pytest.raises(ValueError):
        QuizResult(total_marks_available,1)

@pytest.mark.parametrize("marks_awarded",["5","five",True,False])
def test_quiz_result_constructor_invalid_marks_awarded_type(marks_awarded: object) -> None:
    with pytest.raises(TypeError):
        QuizResult(1,marks_awarded) # type: ignore[arg-type]

@pytest.mark.parametrize("marks_awarded",[9,15])
def test_quiz_result_invalid_marks_awarded(marks_awarded: int) -> None:
    with pytest.raises(ValueError):
        QuizResult(8,marks_awarded)

@pytest.mark.parametrize("total_marks_available,marks_awarded",[(10, 1),(10, 5),(10, 10),(20, 15)])
def test_quiz_result_constructor_valid_total_marks_available_and_marks_awarded_values(total_marks_available: int, marks_awarded: int):
    quiz_result: QuizResult = QuizResult(total_marks_available,marks_awarded)

    assert quiz_result.marks_awarded == marks_awarded 
    assert quiz_result.total_marks_available == total_marks_available

@pytest.mark.parametrize("total_marks_available,marks_awarded,expected_percentage",[(20, 0, 0.0),(20, 5, 25.0),(20, 10, 50.0),(20, 15, 75.0),(20,20,100.0)])
def test_quiz_result_percentage_for_correct_percentage(total_marks_available: int, marks_awarded: int, expected_percentage: float) -> None:
    quiz_result: QuizResult = QuizResult(total_marks_available,marks_awarded)

    assert quiz_result.percentage == pytest.approx(expected_percentage)

@pytest.mark.parametrize("marks_awarded", [-1,-5])
def test_quiz_result_negative_marks_awarded(marks_awarded) -> None:
    with pytest.raises(ValueError):
        QuizResult(10, marks_awarded)

@pytest.mark.parametrize("marks_awarded", [0,1,9,10])
def test_quiz_result_marks_awarded(marks_awarded: int) -> None:
    quiz_result: QuizResult = QuizResult(10, marks_awarded)

    assert quiz_result.marks_awarded == marks_awarded

def test_quiz_result_marks_awarded_one_more_than_total_marks_available() -> None:
    with pytest.raises(ValueError):
        QuizResult(10,11)

def test_quiz_result_setting_values_raises_attribute_error() -> None:
    quiz_result: QuizResult = QuizResult(10,5)
    with pytest.raises(AttributeError):
        quiz_result.marks_awarded = 7

    assert quiz_result.marks_awarded == 5
        
def test_quiz_result_total_and_percentage_stays_the_same_when_trying_to_update_total_marks_available() -> None:
    quiz_result: QuizResult = QuizResult(10,5)
    with pytest.raises(AttributeError):
        quiz_result.total_marks_available = 20

    assert quiz_result.total_marks_available == 10
    assert quiz_result.percentage == 50.0

