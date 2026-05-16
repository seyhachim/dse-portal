from dataclasses import dataclass


@dataclass(frozen=True)
class AssignmentMetricInput:
    assignment_id: int
    expected_submissions: int
    received_submissions: int
    graded_submissions: int
    total_score: float


@dataclass(frozen=True)
class AssignmentMetric:
    assignment_id: int
    completion_rate: float
    grading_rate: float
    average_score: float | None
    missing_submissions: int


def calculate_assignment_metrics(items: list[AssignmentMetricInput]) -> list[AssignmentMetric]:
    metrics: list[AssignmentMetric] = []
    for item in items:
        expected = max(item.expected_submissions, 0)
        received = max(item.received_submissions, 0)
        graded = max(item.graded_submissions, 0)
        metrics.append(
            AssignmentMetric(
                assignment_id=item.assignment_id,
                completion_rate=_rate(received, expected),
                grading_rate=_rate(graded, received),
                average_score=(item.total_score / graded) if graded else None,
                missing_submissions=max(expected - received, 0),
            )
        )
    return metrics


def _rate(numerator: int, denominator: int) -> float:
    if denominator <= 0:
        return 0
    return round(numerator / denominator, 4)
