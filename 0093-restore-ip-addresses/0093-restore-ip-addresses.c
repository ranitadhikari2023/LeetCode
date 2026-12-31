#include <stdlib.h>
#include <string.h>

static void backtrack(const char *s, int n, int pos, int part,
                      char *buf, int len, char **res, int *count)
{
    if (part == 4) {
        if (pos == n) {
            char *ip = malloc(len);       /* len includes the trailing dot */
            memcpy(ip, buf, len);
            ip[len - 1] = '\0';           /* replace that dot with NUL */
            res[(*count)++] = ip;
        }
        return;
    }

    int remaining = n - pos;
    int partsLeft = 4 - part;
    if (remaining < partsLeft || remaining > 3 * partsLeft)
        return;

    int val = 0;
    for (int i = 0; i < 3 && pos + i < n; i++) {
        val = val * 10 + (s[pos + i] - '0');
        if (val > 255)
            break;

        buf[len + i] = s[pos + i];
        buf[len + i + 1] = '.';
        backtrack(s, n, pos + i + 1, part + 1, buf, len + i + 2, res, count);

        if (s[pos] == '0')                /* no leading zeros */
            break;
    }
}

/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
char** restoreIpAddresses(char* s, int* returnSize) {
    /* 3^4 = 81 is an upper bound on the number of ways to split */
    char **res = malloc(81 * sizeof(char *));
    char buf[16];                         /* 12 digits + 4 dots */
    *returnSize = 0;

    backtrack(s, (int)strlen(s), 0, 0, buf, 0, res, returnSize);
    return res;
}