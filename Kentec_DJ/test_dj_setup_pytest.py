# test_dj_setup_pytest.py
# Pytest-based tests for DJ touchpad firmware
# Tests software modules that can be tested without hardware

import subprocess
import sys
import os


def test_random_init():
    """Test that Random_Init initializes the generator"""
    result = subprocess.run(
        ["./test_dj_setup"],
        capture_output=True,
        text=True,
        cwd="Kentec_DJ"
    )
    assert "Random_Init with seed... PASSED" in result.stdout


def test_random_returns_different_values():
    """Test that Random returns different values"""
    result = subprocess.run(
        ["./test_dj_setup"],
        capture_output=True,
        text=True,
        cwd="Kentec_DJ"
    )
    assert "Random returns different values... PASSED" in result.stdout


def test_random_range():
    """Test that Random modulo operation works correctly"""
    result = subprocess.run(
        ["./test_dj_setup"],
        capture_output=True,
        text=True,
        cwd="Kentec_DJ"
    )
    assert "Random modulo operation... PASSED" in result.stdout


def test_random_seeded_reproducibility():
    """Test that same seed produces same sequence"""
    result = subprocess.run(
        ["./test_dj_setup"],
        capture_output=True,
        text=True,
        cwd="Kentec_DJ"
    )
    assert "Same seed produces same sequence... PASSED" in result.stdout


def test_random_distribution():
    """Test basic random distribution"""
    result = subprocess.run(
        ["./test_dj_setup"],
        capture_output=True,
        text=True,
        cwd="Kentec_DJ"
    )
    assert "Random distribution (basic check)... PASSED" in result.stdout


def test_all_tests_pass():
    """Test that all tests pass"""
    result = subprocess.run(
        ["./test_dj_setup"],
        capture_output=True,
        text=True,
        cwd="Kentec_DJ"
    )
    assert result.returncode == 0
    assert "Passed: 5" in result.stdout
    assert "Failed: 0" in result.stdout


def test_summary_output():
    """Test that summary output is correct"""
    result = subprocess.run(
        ["./test_dj_setup"],
        capture_output=True,
        text=True,
        cwd="Kentec_DJ"
    )
    assert "DJ Touchpad Firmware - Unit Tests" in result.stdout
    assert "Random Module Test Summary" in result.stdout


if __name__ == "__main__":
    # Run pytest if this file is executed directly
    sys.exit(subprocess.call([sys.executable, "-m", "pytest", __file__, "-v"]))
