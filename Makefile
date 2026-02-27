CC = gcc
CFLAGS = -I. -I./Kentec_DJ -std=c99 -Wall
LDFLAGS = 

SRCS = tests/test_lcd_tests.c
OBJS = $(SRCS:.c=.o)
TARGET = tests/test_lcd_tests

all: $(TARGET)

$(TARGET): $(OBJS)
	$(CC) $(CFLAGS) -o $@ $^ $(LDFLAGS)

%.o: %.c
	$(CC) $(CFLAGS) -c -o $@ $<

test: $(TARGET)
	./$(TARGET)

clean:
	rm -f $(OBJS) $(TARGET)

.PHONY: all test clean
