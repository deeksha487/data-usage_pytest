from data_usage_tracker import check_data_usage

def test_safe_usage():
    result = check_data_usage("User1", 100, 50)
    assert result["status"] == "Safe"

def test_warning_usage():
    result = check_data_usage("User2", 100, 80)
    assert result["status"] == "Warning"

def test_limit_exceeded():
    result = check_data_usage("User3", 100, 95)
    assert result["status"] == "Limit Exceeded"
