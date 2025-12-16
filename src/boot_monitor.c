#include <stdio.h>
#include <time.h>

int main(void)
{
    time_t now;
    time(&now);

    printf("[QNX FastBoot] System reached operational state at %s", ctime(&now));
    return 0;
}
