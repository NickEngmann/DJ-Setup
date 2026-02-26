#!/usr/bin/env python3
"""
Pytest-based tests for DJ Setup firmware
These tests verify the mock implementation works correctly
"""

import subprocess
import os
import pytest

# Path to the compiled test executable
TEST_EXECUTABLE = os.path.join(os.path.dirname(__file__), "test_dj_setup")


class TestDJSetupFirmware:
    """Test class for DJ Setup firmware"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Ensure test executable exists before running tests"""
        if not os.path.exists(TEST_EXECUTABLE):
            # Compile the test executable
            test_source = os.path.join(os.path.dirname(__file__), "test_dj_setup.c")
            result = subprocess.run(
                ["gcc", "-o", TEST_EXECUTABLE, test_source],
                capture_output=True,
                text=True
            )
            assert result.returncode == 0, f"Compilation failed: {result.stderr}"
    
    def test_all_tests_pass(self):
        """Run all firmware tests and verify they pass"""
        result = subprocess.run(
            [TEST_EXECUTABLE],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0, f"Tests failed: {result.stdout}\n{result.stderr}"
        assert "All tests passed!" in result.stdout, "Expected 'All tests passed!' message not found"
        
        # Verify all individual tests passed
        expected_tests = [
            "Test: LCD_Init",
            "Test: convertColor",
            "Test: LCD_PrintString",
            "Test: LCD_PrintInteger",
            "Test: LCD_PrintHex",
            "Test: LCD_PrintBinary",
            "Test: LCD_SetCursor",
            "Test: LCD_Goto",
            "Test: LCD_SetTextColor",
            "Test: LCD_DrawLine",
            "Test: LCD_DrawRect",
            "Test: LCD_DrawCircle",
            "Test: LCD_ColorFill",
            "Test: Touch_Init",
            "Test: Touch_GetCoords",
            "Test: abs"
        ]
        
        for test_name in expected_tests:
            assert f"{test_name}... PASSED" in result.stdout, f"Expected test result not found: {test_name}"
    
    def test_lcd_initialization(self):
        """Verify LCD initialization works correctly"""
        result = subprocess.run(
            [TEST_EXECUTABLE],
            capture_output=True,
            text=True
        )
        assert "Test: LCD_Init... PASSED" in result.stdout
    
    def test_color_conversion(self):
        """Verify color conversion function works correctly"""
        result = subprocess.run(
            [TEST_EXECUTABLE],
            capture_output=True,
            text=True
        )
        assert "Test: convertColor... PASSED" in result.stdout
    
    def test_text_printing_functions(self):
        """Verify all text printing functions work correctly"""
        result = subprocess.run(
            [TEST_EXECUTABLE],
            capture_output=True,
            text=True
        )
        assert "Test: LCD_PrintString... PASSED" in result.stdout
        assert "Test: LCD_PrintInteger... PASSED" in result.stdout
        assert "Test: LCD_PrintHex... PASSED" in result.stdout
        assert "Test: LCD_PrintBinary... PASSED" in result.stdout
    
    def test_drawing_functions(self):
        """Verify drawing functions can be called without error"""
        result = subprocess.run(
            [TEST_EXECUTABLE],
            capture_output=True,
            text=True
        )
        assert "Test: LCD_DrawLine... PASSED" in result.stdout
        assert "Test: LCD_DrawRect... PASSED" in result.stdout
        assert "Test: LCD_DrawCircle... PASSED" in result.stdout
        assert "Test: LCD_ColorFill... PASSED" in result.stdout
    
    def test_touchpad_functions(self):
        """Verify touchpad functions can be called without error"""
        result = subprocess.run(
            [TEST_EXECUTABLE],
            capture_output=True,
            text=True
        )
        assert "Test: Touch_Init... PASSED" in result.stdout
        assert "Test: Touch_GetCoords... PASSED" in result.stdout


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
