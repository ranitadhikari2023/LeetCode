#include <stdlib.h>
#include <string.h>

/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
int** combine(int n, int k, int* returnSize, int** returnColumnSizes) {
    // C(n, k); each intermediate division is exact
    long long total = 1;
    for (int i = 0; i < k; i++)
        total = total * (n - i) / (i + 1);

    int** result = malloc(total * sizeof(int*));
    *returnColumnSizes = malloc(total * sizeof(int));
    *returnSize = (int)total;

    int comb[20];                       // k <= n <= 20
    for (int i = 0; i < k; i++)
        comb[i] = i + 1;

    for (int row = 0; row < total; row++) {
        result[row] = malloc(k * sizeof(int));
        memcpy(result[row], comb, k * sizeof(int));
        (*returnColumnSizes)[row] = k;

        // Find the rightmost element that can still be increased
        int i = k - 1;
        while (i >= 0 && comb[i] == n - k + i + 1)
            i--;

        if (i < 0) break;               // last combination done

        comb[i]++;
        for (int j = i + 1; j < k; j++)
            comb[j] = comb[j - 1] + 1;
    }

    return result;
}