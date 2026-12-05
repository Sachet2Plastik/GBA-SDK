int _other_function(int *count) {
    __asm__ volatile ("nop"); // force the `nop` instruction

    return *count - 1;
}

void main(void)
{
    int count = 667;
    while(true) {
        count = _other_function(&count);
        if (count <= 0)
            break;
    }
}