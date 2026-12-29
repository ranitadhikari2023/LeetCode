#include <stdlib.h>
#include <string.h>

typedef struct {
    char *buf;
    int len;
    int cap;
} Builder;

static int reserve_builder(Builder *b, int extra) {
    int need = b->len + extra + 1; /* +1 for '\0' */

    if (need <= b->cap) return 1;

    int new_cap = b->cap ? b->cap : 16;
    while (new_cap < need) new_cap *= 2;

    char *new_buf = (char *)realloc(b->buf, new_cap);
    if (!new_buf) return 0;

    b->buf = new_buf;
    b->cap = new_cap;
    return 1;
}

static void append_char(Builder *b, char c) {
    if (!reserve_builder(b, 1)) return;
    b->buf[b->len++] = c;
    b->buf[b->len] = '\0';
}

static void append_bytes(Builder *b, const char *src, int n) {
    if (n <= 0) return;
    if (!reserve_builder(b, n)) return;

    memcpy(b->buf + b->len, src, n);
    b->len += n;
    b->buf[b->len] = '\0';
}

static int is_digit(char c) {
    return c >= '0' && c <= '9';
}

static void decode(const char *s, int *pos, Builder *out) {
    while (s[*pos] != '\0' && s[*pos] != ']') {
        if (is_digit(s[*pos])) {
            int repeat = 0;

            while (is_digit(s[*pos])) {
                repeat = repeat * 10 + (s[*pos] - '0');
                (*pos)++;
            }

            /* Skip '[' */
            if (s[*pos] == '[') (*pos)++;

            Builder child = {0};
            decode(s, pos, &child);

            /* Skip ']' */
            if (s[*pos] == ']') (*pos)++;

            for (int i = 0; i < repeat; i++) {
                append_bytes(out, child.buf, child.len);
            }

            free(child.buf);
        } else {
            append_char(out, s[*pos]);
            (*pos)++;
        }
    }
}

char* decodeString(char* s) {
    Builder out = {0};
    int pos = 0;

    decode(s, &pos, &out);

    if (!out.buf) {
        out.buf = (char *)malloc(1);
        if (!out.buf) return NULL;
        out.buf[0] = '\0';
    }

    return out.buf;
}