#include <stdio.h>

int main(int argc, char **argv) {
    /* Require at least one argument after the program name */
    if (argc < 2) {
        printf("need arg\n");
        return 1;
    }

    /* Pass a fixed "%s" format string so argv[1] is printed literally
       rather than interpreted as format specifiers (e.g., %x, %s, %n) */
    printf("%s", argv[1]);
    return 0;
}