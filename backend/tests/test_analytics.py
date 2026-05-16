from app.domain.analytics import AssignmentMetricInput, calculate_assignment_metrics


def test_assignment_metrics_calculate_completion_and_missing_work():
    metrics = calculate_assignment_metrics(
        [
            AssignmentMetricInput(
                assignment_id=10,
                expected_submissions=20,
                received_submissions=15,
                graded_submissions=10,
                total_score=840,
            )
        ]
    )

    assert metrics[0].completion_rate == 0.75
    assert metrics[0].grading_rate == 0.6667
    assert metrics[0].average_score == 84
    assert metrics[0].missing_submissions == 5


def test_assignment_metrics_handle_empty_course_safely():
    metrics = calculate_assignment_metrics(
        [
            AssignmentMetricInput(
                assignment_id=11,
                expected_submissions=0,
                received_submissions=0,
                graded_submissions=0,
                total_score=0,
            )
        ]
    )

    assert metrics[0].completion_rate == 0
    assert metrics[0].grading_rate == 0
    assert metrics[0].average_score is None
    assert metrics[0].missing_submissions == 0
