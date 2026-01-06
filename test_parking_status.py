import subprocess
import sys


def run_program(args):
    """
    Helper function to run the parking_status.py program
    """
    return subprocess.run(
        [sys.executable, "parking_status.py"] + args,
        capture_output=True,
        text=True
    )


def test_plenty_of_space():
    result = run_program(["Mall", "200", "150"])
    assert "Plenty of Space" in result.stdout


def test_limited_space():
    result = run_program(["CityMall", "100", "90"])
    assert "Limited Space" in result.stdout


def test_parking_full():
    result = run_program(["SmallLot", "20", "19"])
    assert "Parking Full" in result.stdout
