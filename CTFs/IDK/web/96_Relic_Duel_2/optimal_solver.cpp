// Exact MDP solver for Relic Duel medium mode under the ideal-random model.
// V(R,P,D,s): player's maximum probability of finishing the match with >=45
// points, when |R|=|P|=|D|=m rounds remain, R is the set of unrevealed relics,
// P/D are remaining cards, and current player score is s.  The current relic
// is assumed uniform over R before it is revealed; the player chooses after
// seeing it.  The dealer's bid distribution is the exact f_w distribution.
#include <bits/stdc++.h>
using namespace std;

static int bit(int c){ return 1 << (c-1); }
static int popc(unsigned x){ return __builtin_popcount(x); }

struct KeyHash {
    size_t operator()(uint64_t x) const noexcept {
        x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
        x ^= x >> 27; x *= 0x94d049bb133111ebULL;
        x ^= x >> 31; return (size_t)x;
    }
};

int card_list[1024][11], card_cnt[1024];
int relic_list[1024][11], relic_cnt[1024];
int mask_sum[1024];
int weight_table[11][1024][11], weight_total[11][1024], dist_cnt[11][1024];
// dealer distribution per (relic, dealer mask): cards and cumulative numerators
int dist_cards[11][1024][10];
int dist_weights[11][1024][10];
int weight_total2[11][1024];

unordered_map<uint64_t,double,KeyHash> memo;
long long calls=0, hits=0, misses=0;
int maxdepth=0;

static inline uint64_t make_key(unsigned R, unsigned P, unsigned D, int s) {
    return (uint64_t)R | ((uint64_t)P<<10) | ((uint64_t)D<<20) | ((uint64_t)s<<30);
}

double solve(unsigned R, unsigned P, unsigned D, int s) {
    if (s >= 45) return 1.0;
    if (s + mask_sum[R] < 45) return 0.0;
    int m = popc(R);
    if (m == 0) return 0.0; // s<45 already handled
    uint64_t key = make_key(R,P,D,s);
    auto it = memo.find(key);
    if (it != memo.end()) { hits++; return it->second; }

    double total_val = 0.0;
    // iterate relics in R
    for (int ri = 0; ri < relic_cnt[R]; ++ri) {
        int r = relic_list[R][ri];
        unsigned R2 = R ^ bit(r);
        double best = -1.0;
        // player cards
        for (int pi = 0; pi < card_cnt[P]; ++pi) {
            int p = card_list[P][pi];
            unsigned P2 = P ^ bit(p);
            int n = dist_cnt[r][D];
            int tot = weight_total2[r][D];
            double ev = 0.0;
            for (int ci = 0; ci < n; ++ci) {
                int c = dist_cards[r][D][ci];
                int w = dist_weights[r][D][ci];
                unsigned D2 = D ^ bit(c);
                int ns = s + (p > c ? r : 0);
                double v;
                if (ns >= 45) v = 1.0;
                else if (ns + mask_sum[R2] < 45) v = 0.0;
                else v = solve(R2, P2, D2, ns);
                ev += (double)w / (double)tot * v;
            }
            if (ev > best) best = ev;
        }
        total_val += best;
    }
    double val = total_val / (double)m;
    memo.emplace(key, val);
    misses++;
    return val;
}

void init_tables() {
    for (int m = 0; m < 1024; ++m) {
        mask_sum[m] = 0;
        card_cnt[m] = 0;
        relic_cnt[m] = 0;
        for (int c = 1; c <= 10; ++c) {
            if (m & bit(c)) {
                card_list[m][card_cnt[m]++] = c;
                relic_list[m][relic_cnt[m]++] = c;
                mask_sum[m] += c;
            }
        }
    }
    for (int r = 1; r <= 10; ++r) {
        for (int D = 0; D < 1024; ++D) {
            int tot = 0, n = 0;
            for (int c = 1; c <= 10; ++c) {
                if (D & bit(c)) {
                    int d = abs(c - r) + 6;
                    int w = d * d;
                    dist_cards[r][D][n] = c;
                    dist_weights[r][D][n] = w;
                    tot += w;
                    n++;
                }
            }
            dist_cnt[r][D] = n;
            weight_total2[r][D] = tot;
        }
    }
}

int main(int argc, char** argv) {
    init_tables();
    memo.reserve(1<<20);
    auto t0 = chrono::steady_clock::now();
    double v = solve(1023, 1023, 1023, 0);
    auto t1 = chrono::steady_clock::now();
    double sec = chrono::duration<double>(t1-t0).count();
    printf("optimal qualify probability = %.12f\n", v);
    printf("memo size=%zu hits=%lld misses=%lld time=%.2fs\n", memo.size(), hits, misses, sec);
    return 0;
}
