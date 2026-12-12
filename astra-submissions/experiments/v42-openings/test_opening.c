/* Build with v42 engine sources excluding the two front ends. */
#define _POSIX_C_SOURCE 199309L
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "gtcfr.h"
#include "opening.h"

int main(void) {
    fow_init();
    Position p;
    pos_start(&p);
    MoveList moves;
    generate_moves(&p, &moves);
    GtcfrParams gp = {0};
    SearchResult r = {0};
    char view[65];
    observation(&p, WHITE, view);
    uint64_t key = opening_extend(opening_extend(14695981039346656037ULL, "w"), view);
    assert(opening_pick(key, 1, &moves, &gp, &r));
    assert(r.move == MAKE_MOVE(11, 27, NO_PIECE));
    assert(!opening_pick(key ^ 1ULL, 1, &moves, &gp, &r));
    Move veto = r.move;
    gp.avoid = &veto;
    gp.avoid_count = 1;
    assert(!opening_pick(key, 1, &moves, &gp, &r));
    gp.avoid_count = 0;
    moves.count = 0;
    assert(!opening_pick(key, 1, &moves, &gp, &r));

    /* Three equal targets in jjo4av71. The risk estimates are synthetic. */
    pos_clear(&p);
    pos_put(&p, 35, WHITE, PAWN);
    p.side = BLACK;
    moves.count = 3;
    moves.moves[0] = MAKE_MOVE(42,35,NO_PIECE);
    moves.moves[1] = MAKE_MOVE(44,35,NO_PIECE);
    moves.moves[2] = MAKE_MOVE(45,35,NO_PIECE);
    Move extra[256];
    int out[256] = {0};
    double k[256] = {.002,.003,0}, kt[256] = {0};
    double q[256] = {0}, qt[256] = {0}, piece[256] = {0}, cost[256]={-1,-1,-1};
    #define CHECK(n) assert(opening_recaptures(&moves,&p,out,extra,k,kt,q,qt,piece,cost)==(n))
    CHECK(2);
    assert(extra[0] == moves.moves[0] && extra[1] == moves.moves[1]);
    out[2] = 1; CHECK(0); out[2] = 0;
    out[0] = 1; CHECK(1); out[0] = 0;
    kt[2] = 1e-8; CHECK(0); kt[2] = 0;
    q[2] = .001; CHECK(0); q[2] = 0;
    qt[2] = .001; CHECK(0); qt[2] = 0;
    piece[2] = .001; CHECK(0); piece[2] = 0;
    cost[2] = -.5; CHECK(0); cost[2] = -1;
    moves.moves[2] = MAKE_MOVE(45,36,NO_PIECE); CHECK(0);
    moves.moves[2] = MAKE_MOVE(45,35,QUEEN); CHECK(0);
    moves.moves[2] = MAKE_MOVE(45,35,NO_PIECE);
    pos_remove(&p, 35); CHECK(0);
    puts("opening and recapture tests passed");
    return 0;
}
