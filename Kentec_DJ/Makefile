# Makefile for DJ Touchpad Firmware Tests

CC = gcc
CFLAGS = -Wall -Wextra -std=c99 -I.

# Test executable
TEST_SRC = test_dj_setup.c random.c
TEST_OBJ = $(TEST_SRC:.c=.o)
TEST_EXE = test_dj_setup

# Default target
all: test

# Compile test executable
$(TEST_EXE): $(TEST_OBJ)
	$(CC) $(CFLAGS) -o $@ $^

# Compile object files
%.o: %.c
	$(CC) $(CFLAGS) -c -o $@ $<

# Run tests
test: $(TEST_EXE)
	./$(TEST_EXE)

# Clean up
clean:
	rm -f *.o $(TEST_EXE)

.PHONY: all test clean
