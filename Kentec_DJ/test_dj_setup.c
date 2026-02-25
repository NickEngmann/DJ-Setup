// test_dj_setup.c
// Unit tests for DJ touchpad firmware components
// Tests software modules that can be tested without hardware

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <stdbool.h>
#include "random.h"

// Test suite for random number generator
static int random_tests_passed = 0;
static int random_tests_failed = 0;

void test_random_init(void) {
    printf("Test: Random_Init with seed... ");
    Random_Init(12345);
    printf("PASSED\n");
    random_tests_passed++;
}

void test_random_returns_different_values(void) {
    printf("Test: Random returns different values... ");
    Random_Init(54321);
    unsigned long val1 = Random();
    unsigned long val2 = Random();
    unsigned long val3 = Random();
    
    if (val1 != val2 && val2 != val3 && val1 != val3) {
        printf("PASSED\n");
        random_tests_passed++;
    } else {
        printf("FAILED - values not different enough\n");
        random_tests_failed++;
    }
}

void test_random_range(void) {
    printf("Test: Random modulo operation... ");
    Random_Init(99999);
    
    int max_val = 100;
    int all_in_range = 1;
    
    for (int i = 0; i < 50; i++) {
        unsigned long r = Random();
        int mod_val = r % max_val;
        if (mod_val < 0 || mod_val >= max_val) {
            all_in_range = 0;
            break;
        }
    }
    
    if (all_in_range) {
        printf("PASSED\n");
        random_tests_passed++;
    } else {
        printf("FAILED - modulo values out of range\n");
        random_tests_failed++;
    }
}

void test_random_seeded_reproducibility(void) {
    printf("Test: Same seed produces same sequence... ");
    
    Random_Init(77777);
    unsigned long seq1[5];
    for (int i = 0; i < 5; i++) {
        seq1[i] = Random();
    }
    
    Random_Init(77777);
    unsigned long seq2[5];
    for (int i = 0; i < 5; i++) {
        seq2[i] = Random();
    }
    
    bool same = true;
    for (int i = 0; i < 5; i++) {
        if (seq1[i] != seq2[i]) {
            same = false;
            break;
        }
    }
    
    if (same) {
        printf("PASSED\n");
        random_tests_passed++;
    } else {
        printf("FAILED - sequences differ\n");
        random_tests_failed++;
    }
}

void test_random_distribution(void) {
    printf("Test: Random distribution (basic check)... ");
    Random_Init(11111);
    
    int count[10] = {0};
    int num_samples = 1000;
    
    for (int i = 0; i < num_samples; i++) {
        unsigned long r = Random();
        int bucket = r % 10;
        count[bucket]++;
    }
    
    // Check that no bucket is completely empty (very unlikely with good RNG)
    bool has_all_buckets = true;
    for (int i = 0; i < 10; i++) {
        if (count[i] == 0) {
            has_all_buckets = false;
            break;
        }
    }
    
    if (has_all_buckets) {
        printf("PASSED\n");
        random_tests_passed++;
    } else {
        printf("FAILED - some buckets empty\n");
        random_tests_failed++;
    }
}

// Test suite summary
void print_test_summary(void) {
    printf("\n========================================\n");
    printf("Random Module Test Summary\n");
    printf("========================================\n");
    printf("Passed: %d\n", random_tests_passed);
    printf("Failed: %d\n", random_tests_failed);
    printf("Total:  %d\n", random_tests_passed + random_tests_failed);
    printf("========================================\n");
}

int main(void) {
    printf("DJ Touchpad Firmware - Unit Tests\n");
    printf("===================================\n\n");
    
    // Run all random generator tests
    test_random_init();
    test_random_returns_different_values();
    test_random_range();
    test_random_seeded_reproducibility();
    test_random_distribution();
    
    print_test_summary();
    
    return (random_tests_failed > 0) ? 1 : 0;
}
