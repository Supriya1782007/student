from student import calculate_result


def test_total_marks():
    total, percentage, result, eligibility = calculate_result("Asha", [80, 70, 60, 90, 100])
    assert total == 400


def test_percentage():
    total, percentage, result, eligibility = calculate_result("Asha", [80, 70, 60, 90, 100])
    assert percentage == 80


def test_pass_result():
    total, percentage, result, eligibility = calculate_result("Asha", [50, 60, 70, 80, 90])
    assert result == "Pass"


def test_fail_result():
    total, percentage, result, eligibility = calculate_result("Asha", [50, 60, 20, 80, 90])
    assert result == "Fail"


def test_eligible_above_60():
    total, percentage, result, eligibility = calculate_result("Asha", [70, 80, 65, 75, 90])
    assert eligibility == "Eligible"


def test_ineligible_below_60():
    total, percentage, result, eligibility = calculate_result("Asha", [40, 50, 60, 55, 50])
    assert eligibility == "Ineligible"


def test_ineligible_at_60():
    total, percentage, result, eligibility = calculate_result("Asha", [60, 60, 60, 60, 60])
    assert eligibility == "Ineligible"