#include "common.h"
#include "dclear.h"

void _bait_func()
{
    while (true) {
        ;
    }
}

void _more_bait_func()
{
    while (true) {
        ;
    }
}

void main(u32 r15, u32 r14, u32 r13)
{
    (void)r15;
    (void)r14;
    (void)r13;
    while (true) {
        dclear();
    }
}