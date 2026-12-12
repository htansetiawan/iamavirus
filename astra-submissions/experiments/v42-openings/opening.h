/* Opening policy over our private observation and action history. */
#ifndef ASTRA_OPENING_H
#define ASTRA_OPENING_H

typedef struct {
    uint64_t key;
    char uci[6];
    unsigned support;
} OpeningRow;
#include "openings.inc"

static uint64_t opening_extend(uint64_t h, const char *s) {
    while (*s) h = (h ^ (unsigned char)*s++) * 1099511628211ULL;
    return h;
}

static uint64_t opening_seed(uint64_t fallback) {
    if (getenv("FOW_SEED")) return fallback;
    struct timespec t;
    if (clock_gettime(CLOCK_MONOTONIC, &t) != 0) return fallback;
    return (uint64_t)t.tv_sec * 1000000000ULL + (uint64_t)t.tv_nsec;
}

/* Only the intersection of the view-legal and guard-surviving moves.
 * Keep the relative frequencies of surviving demonstrations. */
static int opening_pick(uint64_t key, uint64_t seed, const MoveList *allowed,
                        const GtcfrParams *gp, SearchResult *r) {
    size_t lo = 0, hi = sizeof openings / sizeof *openings;
    while (lo < hi) {
        const size_t mid = (lo + hi) / 2;
        if (openings[mid].key < key) lo = mid + 1;
        else hi = mid;
    }
    unsigned weights[256] = {0}, total = 0;
    for (size_t j = lo; j < sizeof openings / sizeof *openings && openings[j].key == key; ++j) {
        for (int i = 0; i < allowed->count; ++i) {
            const Move m = allowed->moves[i];
            char u[6]; move_to_uci(m, u);
            if (strcmp(u, openings[j].uci)) continue;
            int blocked = 0;
            for (int k = 0; k < gp->avoid_count; ++k) blocked |= gp->avoid[k] == m;
            if (!blocked) {
                weights[i] = openings[j].support;
                total += weights[i];
            }
            break;
        }
    }
    if (!total) return 0;
    unsigned draw = (unsigned)(history_mix(seed, key) % total);
    for (int i = 0; i < allowed->count; ++i) {
        if (draw < weights[i]) {
            r->move = allowed->moves[i];
            r->our_moves = allowed->count;
            r->probability = (double)weights[i] / total;
            fprintf(stderr, "astra: opening %016llx support=%u/%u\n",
                    (unsigned long long)key, weights[i], total);
            return 1;
        }
        draw -= weights[i];
    }
    return 0;
}

/* Occupied capture targets of view-legal moves are visible to the mover.
 * A zero-risk witness is never itself removed. Bucket by square so we only
 * compare alternatives capturing the same piece. */
static int opening_recaptures(const MoveList *moves, const Position *p,
        const int out[256], Move *extra, const double *k, const double *kt,
        const double *q, const double *qt, const double *piece, const double *cost) {
    int head[64] = {0}, next[256], n = 0;
    for (int j = 0; j < moves->count; ++j) {
        const int dest = MOVE_TO(moves->moves[j]);
        if (out[j] || k[j] > 0 || kt[j] > 0 || MOVE_PROMO(moves->moves[j]) != NO_PIECE ||
            p->color[dest] != (p->side ^ 1)) continue;
        next[j] = head[dest];
        head[dest] = j+1;
    }
    for (int i = 0; i < moves->count; ++i) {
        const Move m = moves->moves[i];
        if (out[i] || (k[i] == 0 && kt[i] == 0) || MOVE_PROMO(m) != NO_PIECE) continue;
        for (int j = head[MOVE_TO(m)]-1; j >= 0; j = next[j]-1) {
            if (q[j] <= q[i] && qt[j] <= qt[i] && piece[j] <= piece[i] &&
                cost[j] <= cost[i] + 1e-9) {
                extra[n++] = m;
                break;
            }
        }
    }
    return n;
}
#endif
