#!/usr/bin/env python3
"""
Test suite for Kentec DJ Touchpad LCD functionality
This tests the LCD display functions and touch handling logic
"""

import os
import sys
import re
import pytest

# Test file structure
class TestFileStructure:
    """Test that all expected source files exist"""
    
    def test_main_file_exists(self):
        """Test that LCDTestMain.c exists"""
        assert os.path.exists("LCDTestMain.c"), "Main file LCDTestMain.c not found"
    
    def test_lcd_header_exists(self):
        """Test that SSD2119.h exists"""
        assert os.path.exists("SSD2119.h"), "LCD header SSD2119.h not found"
    
    def test_lcd_tests_exists(self):
        """Test that LCDTests.h exists"""
        assert os.path.exists("LCDTests.h"), "LCD tests header LCDTests.h not found"
    
    def test_random_header_exists(self):
        """Test that random.h exists"""
        assert os.path.exists("random.h"), "Random header random.h not found"


class TestLCDFunctions:
    """Test LCD display functions"""
    
    def test_convert_color_macro(self):
        """Test color conversion function exists"""
        with open("SSD2119.h", "r") as f:
            content = f.read()
        assert "convertColor" in content, "convertColor function not found in SSD2119.h"
    
    def test_lcd_init_function(self):
        """Test LCD initialization function exists"""
        with open("SSD2119.h", "r") as f:
            content = f.read()
        assert "LCD_Init" in content, "LCD_Init function not found in SSD2119.h"
    
    def test_lcd_print_functions(self):
        """Test LCD printing functions exist"""
        with open("SSD2119.h", "r") as f:
            content = f.read()
        required_functions = [
            "LCD_PrintChar",
            "LCD_PrintString",
            "LCD_SetCursor",
            "LCD_Goto"
        ]
        for func in required_functions:
            assert func in content, f"{func} function not found in SSD2119.h"
    
    def test_lcd_drawing_functions(self):
        """Test LCD drawing functions exist"""
        with open("SSD2119.h", "r") as f:
            content = f.read()
        required_functions = [
            "LCD_DrawPixelRGB",
            "LCD_DrawLine",
            "LCD_DrawRect",
            "LCD_DrawFilledCircle",
            "LCD_DrawFilledRect"
        ]
        for func in required_functions:
            assert func in content, f"{func} function not found in SSD2119.h"


class TestTouchFunctions:
    """Test touch input functions"""
    
    def test_touch_init_function(self):
        """Test touch initialization function exists"""
        with open("SSD2119.h", "r") as f:
            content = f.read()
        assert "Touch_Init" in content, "Touch_Init function not found in SSD2119.h"
    
    def test_touch_read_functions(self):
        """Test touch reading functions exist"""
        with open("SSD2119.h", "r") as f:
            content = f.read()
        required_functions = [
            "Touch_ReadX",
            "Touch_ReadY",
            "Touch_ReadZ1",
            "Touch_ReadZ2",
            "Touch_GetCoords"
        ]
        for func in required_functions:
            assert func in content, f"{func} function not found in SSD2119.h"


class TestLCDTestsFunctions:
    """Test LCD test functions"""
    
    def test_print_ascii_function(self):
        """Test PrintAsciiChars function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "PrintAsciiChars" in content, "PrintAsciiChars function not found in LCDTests.h"
    
    def test_blast_chars_function(self):
        """Test BlastChars function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "BlastChars" in content, "BlastChars function not found in LCDTests.h"
    
    def test_test_string_output_function(self):
        """Test TestStringOutput function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "TestStringOutput" in content, "TestStringOutput function not found in LCDTests.h"
    
    def test_random_rectangles_function(self):
        """Test RandomRectangles function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "RandomRectangles" in content, "RandomRectangles function not found in LCDTests.h"
    
    def test_moving_color_bars_function(self):
        """Test MovingColorBars function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "MovingColorBars" in content, "MovingColorBars function not found in LCDTests.h"
    
    def test_random_color_fill_function(self):
        """Test RandomColorFill function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "RandomColorFill" in content, "RandomColorFill function not found in LCDTests.h"
    
    def test_bw_wait_fill_function(self):
        """Test BWWaitFill function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "BWWaitFill" in content, "BWWaitFill function not found in LCDTests.h"
    
    def test_line_spin_function(self):
        """Test LineSpin function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "LineSpin" in content, "LineSpin function not found in LCDTests.h"
    
    def test_printf_test_function(self):
        """Test printfTest function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "printfTest" in content, "printfTest function not found in LCDTests.h"
    
    def test_char_test_function(self):
        """Test charTest function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "charTest" in content, "charTest function not found in LCDTests.h"
    
    def test_sizeof_stuff_function(self):
        """Test sizeofStuff function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "sizeofStuff" in content, "sizeofStuff function not found in LCDTests.h"
    
    def test_random_circle_function(self):
        """Test RandomCircle function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "RandomCircle" in content, "RandomCircle function not found in LCDTests.h"
    
    def test_circle_buttons_function(self):
        """Test CircleButtons function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "CircleButtons" in content, "CircleButtons function not found in LCDTests.h"
    
    def test_touch_counter_function(self):
        """Test touchDebug function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "touchDebug" in content, "touchDebug function not found in LCDTests.h"
    
    def test_print_touch_coords_function(self):
        """Test Print_TouchCoords function exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "Print_TouchCoords" in content, "Print_TouchCoords function not found in LCDTests.h"


class TestTouchGridLogic:
    """Test touch grid coordinate logic"""
    
    def test_touch_coordinates_defined(self):
        """Test that touch coordinates are defined in touchDebug function"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        
        # Check for touch coordinate regions
        regions = [
            "TouchR2C1",  # Row 2, Column 1
            "TouchR2C2",  # Row 2, Column 2
            "TouchR2C3",  # Row 2, Column 3
            "TouchR2C4",  # Row 2, Column 4
            "TouchR3C1",  # Row 3, Column 1
            "TouchR3C2",  # Row 3, Column 2
            "TouchR3C3",  # Row 3, Column 3
            "TouchR3C4"   # Row 3, Column 4
        ]
        
        for region in regions:
            assert region in content, f"{region} not found in LCDTests.h"
    
    def test_touch_counter_logic(self):
        """Test touch counter logic exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "TouchCounter" in content, "TouchCounter not found in LCDTests.h"
        assert "TouchCounter++" in content, "TouchCounter increment not found in LCDTests.h"
    
    def test_x_y_coordinates(self):
        """Test X and Y coordinate variables exist"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "xVal" in content, "xVal not found in LCDTests.h"
        assert "yVal" in content, "yVal not found in LCDTests.h"
        assert "blahX" in content, "blahX not found in LCDTests.h"
        assert "blahY" in content, "blahY not found in LCDTests.h"


class TestRandomNumberGenerator:
    """Test random number generator functionality"""
    
    def test_random_init_function(self):
        """Test Random_Init function exists in main"""
        with open("LCDTestMain.c", "r") as f:
            content = f.read()
        assert "Random_Init" in content, "Random_Init not found in LCDTestMain.c"
    
    def test_random_function_usage(self):
        """Test Random function is used in tests"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "Random()" in content, "Random() function not used in LCDTests.h"


class TestSpriteData:
    """Test sprite data structure"""
    
    def test_sprite_data_exists(self):
        """Test that testSprite4BPP sprite data exists"""
        with open("LCDTests.h", "r") as f:
            content = f.read()
        assert "testSprite4BPP" in content, "testSprite4BPP sprite not found in LCDTests.h"
        # Check for sprite dimensions (8x16 = 128 bytes for 4BPP)
        assert "0xFF" in content, "Sprite data not found in LCDTests.h"


class TestMainFunction:
    """Test main function structure"""
    
    def test_main_exists(self):
        """Test that main function exists"""
        with open("LCDTestMain.c", "r") as f:
            content = f.read()
        assert "int main(void)" in content or "int main()" in content, "main function not found in LCDTestMain.c"
    
    def test_main_initialization(self):
        """Test main function initializes all required components"""
        with open("LCDTestMain.c", "r") as f:
            content = f.read()
        
        required_initializations = [
            "PLL_Init",
            "LCD_Init",
            "Random_Init",
            "Touch_Init",
            "Buttons_Init"
        ]
        
        for init in required_initializations:
            assert init in content, f"{init} not called in main function"
    
    def test_main_loop(self):
        """Test main function has infinite loop"""
        with open("LCDTestMain.c", "r") as f:
            content = f.read()
        assert "for(;;)" in content or "while(1)" in content, "Infinite loop not found in main function"
    
    def test_main_calls_touch_debug(self):
        """Test main function calls touchDebug"""
        with open("LCDTestMain.c", "r") as f:
            content = f.read()
        assert "touchDebug" in content, "touchDebug not called in main function"


class TestHardwareDependencies:
    """Test hardware dependency declarations"""
    
    def test_microcontroller_header(self):
        """Test LM4F120H5QR header is included"""
        with open("LCDTestMain.c", "r") as f:
            content = f.read()
        assert "lm4f120h5qr.h" in content, "LM4F120H5QR header not included in LCDTestMain.c"
    
    def test_clock_initialization(self):
        """Test PLL clock initialization exists"""
        with open("LCDTestMain.c", "r") as f:
            content = f.read()
        assert "PLL_Init" in content, "PLL_Init not found in LCDTestMain.c"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
