char findKthBit(int n, int k) {
    int invert = 0;
    while (n > 1) {
        int mid = 1 << (n - 1);
        if (k == mid) {
            return invert ? '0' : '1';
        }
        if (k > mid) {
            k = (mid << 1) - k;
            invert ^= 1;
        }
        --n;
    }
    return invert ? '1' : '0';
}