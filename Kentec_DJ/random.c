// random.c
// Linear congruential generator
// From Numerical Recipes by Press et al.
// Jonathan Valvano

#include "random.h"

// Linear congruential generator parameters
// These are the same parameters used in Numerical Recipes
#define A 1664525
#define C 1013904223
#define M 4294967296UL  // 2^32

static unsigned long seed = 1;

// Initialize the random number generator with a seed
void Random_Init(unsigned long initSeed) {
    seed = initSeed;
}

// Generate a random 32-bit number using linear congruential method
unsigned long Random(void) {
    seed = (A * seed + C) % M;
    return seed;
}
