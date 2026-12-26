// Pictures between two rendered key pictures: every visible point is followed back to both keys (exact geometry, exact cameras) and its colour is read there.
#include <math.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
typedef struct { float o[3], d[3], r[3], u[3], f, cx, cy; } Cam;
static inline void pj(const Cam *c, const float *P, float *q) { float a = P[0] - c->o[0], b = P[1] - c->o[1], e = P[2] - c->o[2]; float z = -(a * c->d[0] + b * c->d[1] + e * c->d[2]); float iz = 1.f / z; q[0] = c->cx + c->f * (a * c->r[0] + b * c->r[1] + e * c->r[2]) * iz; q[1] = c->cy - c->f * (a * c->u[0] + b * c->u[1] + e * c->u[2]) * iz; q[2] = iz; }
void project_all(const Cam *c, const float *X, int n, float *S) { for (int i = 0; i < n; i++) pj(c, X + 3 * i, S + 3 * i); }

// depth and triangle number for the window x0..x1, y0..y1 with ss x ss samples a pixel
void raster(const float *S, const int *T, const uint8_t *on, int nt, int ss, int x0, int y0, int x1, int y1, float *iz, int *id) {
  int W = (x1 - x0) * ss, H = (y1 - y0) * ss; memset(iz, 0, sizeof(float) * (size_t)W * H); memset(id, 0xff, sizeof(int) * (size_t)W * H);
  for (int t = 0; t < nt; t++) {
    if (!on[t]) continue;
    const float *a = S + 3 * T[3 * t], *b = S + 3 * T[3 * t + 1], *c = S + 3 * T[3 * t + 2]; if (a[2] <= 0 || b[2] <= 0 || c[2] <= 0) continue;
    float ax = (a[0] - x0) * ss - .5f, ay = (a[1] - y0) * ss - .5f, bx = (b[0] - x0) * ss - .5f, by = (b[1] - y0) * ss - .5f, cx = (c[0] - x0) * ss - .5f, cy = (c[1] - y0) * ss - .5f;
    float mnx = fminf(ax, fminf(bx, cx)), mxx = fmaxf(ax, fmaxf(bx, cx)), mny = fminf(ay, fminf(by, cy)), mxy = fmaxf(ay, fmaxf(by, cy));
    if (mxx < 0 || mxy < 0 || mnx > W - 1 || mny > H - 1) continue;
    int i0 = (int)ceilf(fmaxf(mnx, 0)), i1 = (int)floorf(fminf(mxx, W - 1)), j0 = (int)ceilf(fmaxf(mny, 0)), j1 = (int)floorf(fminf(mxy, H - 1)); if (i0 > i1 || j0 > j1) continue;
    double ar = (double)(bx - ax) * (cy - ay) - (double)(by - ay) * (cx - ax); if (fabs(ar) < 1e-9) continue; double k = 1. / ar;
    double w0x = (by - cy) * k, w0y = (cx - bx) * k, w0c = ((double)bx * cy - (double)by * cx) * k, w1x = (cy - ay) * k, w1y = (ax - cx) * k, w1c = ((double)cx * ay - (double)cy * ax) * k;
    for (int j = j0; j <= j1; j++) {
      double u0 = w0y * j + w0c, v0 = w1y * j + w1c; double lo = i0, hi = i1;     // span of this row
      double E[3][2] = {{w0x, u0}, {w1x, v0}, {-w0x - w1x, 1 - u0 - v0}}; int ok = 1;
      for (int e = 0; e < 3; e++) { double m = E[e][0], q = E[e][1] + 1e-7; if (fabs(m) < 1e-12) { if (q < 0) { ok = 0; break; } } else { double x = -q / m; if (m > 0) { if (x > lo) lo = x; } else if (x < hi) hi = x; } }
      if (!ok || lo > hi) continue; int p = (int)ceil(lo - 1e-9), r = (int)floor(hi + 1e-9); float *zr = iz + (size_t)j * W; int *ir = id + (size_t)j * W;
      float dz = (float)(w0x * a[2] + w1x * b[2] - (w0x + w1x) * c[2]), z = (float)((u0 + w0x * p) * a[2] + (v0 + w1x * p) * b[2] + (1 - u0 - v0 - (w0x + w1x) * p) * c[2]);
      for (int i = p; i <= r; i++, z += dz) if (z > zr[i]) { zr[i] = z; ir[i] = t; }
    }
  }
}

typedef struct { const float *X; const uint8_t *vis, *mat; const float *iz; const int *id; const float *P; Cam c; } Src;
static int W, H; static const int *TR, *OB; static const uint8_t *KD, *MT;     // kind: 0 still, 1 moves as a body, 2 changes its shape
static inline void bary(const float *S, int t, float x, float y, float *w) {
  const float *a = S + 3 * TR[3 * t], *b = S + 3 * TR[3 * t + 1], *c = S + 3 * TR[3 * t + 2]; double ar = (double)(b[0] - a[0]) * (c[1] - a[1]) - (double)(b[1] - a[1]) * (c[0] - a[0]); if (fabs(ar) < 1e-9) { w[0] = w[1] = w[2] = 1.f / 3; return; }
  double u = ((double)(b[0] - x) * (c[1] - y) - (double)(b[1] - y) * (c[0] - x)) / ar, v = ((double)(c[0] - x) * (a[1] - y) - (double)(c[1] - y) * (a[0] - x)) / ar; double p = u * a[2], q = v * b[2], r = (1 - u - v) * c[2], s = p + q + r; w[0] = p / s; w[1] = q / s; w[2] = r / s; }
static inline void at(const float *X, int t, const float *w, float *P) { const float *a = X + 3 * TR[3 * t], *b = X + 3 * TR[3 * t + 1], *c = X + 3 * TR[3 * t + 2]; for (int k = 0; k < 3; k++) P[k] = w[0] * a[k] + w[1] * b[k] + w[2] * c[k]; }
static inline void cr(float t, float *w) { float t2 = t * t, t3 = t2 * t; w[0] = -.5f * t3 + t2 - .5f * t; w[1] = 1.5f * t3 - 2.5f * t2 + 1; w[2] = -1.5f * t3 + 2 * t2 + .5f * t; w[3] = .5f * t3 - .5f * t2; }
// 2 = clean, 1 = only some of the neighbours fit, 0 = hidden in that key
static int look(const Src *s, int t, const float *P, int stay, float *out, int force) {
  float q[3]; pj(&s->c, P, q); float x = q[0] - .5f, y = q[1] - .5f; int i = (int)floorf(x), j = (int)floorf(y); if (i < -1 || j < -1 || i > W - 1 || j > H - 1) return 0;
  float fx = x - i, fy = y - j, z = 1 / q[2], ws = 0, C[4] = {0, 0, 0, 0}; int n = 0, mv = KD[t] != 0;
  for (int a = 0; a < 4; a++) {
    int u = i + (a & 1), v = j + (a >> 1); u = u < 0 ? 0 : u > W - 1 ? W - 1 : u; v = v < 0 ? 0 : v > H - 1 ? H - 1 : v; size_t p = (size_t)v * W + u; int e = s->id[p]; if (e < 0) continue;
    if (fabsf(1 / s->iz[p] - z) > .35f) continue;
    if (OB[e] == OB[t]) { if (s->mat[e] != MT[t]) continue; } else if (mv || KD[e]) continue;
    float w = ((a & 1) ? fx : 1 - fx) * ((a >> 1) ? fy : 1 - fy) + 1e-3f; const float *c = s->P + 4 * p; for (int k = 0; k < 4; k++) C[k] += w * c[k]; ws += w; n++;
  }
  if (n == 4 && i >= 1 && j >= 1 && i < W - 2 && j < H - 2) {
    float a[4], b[4]; cr(fx, a); cr(fy, b); float o[4] = {0, 0, 0, 0}; for (int v = 0; v < 4; v++) { const float *c = s->P + 4 * ((size_t)(j - 1 + v) * W + i - 1); for (int u = 0; u < 4; u++, c += 4) { float w = a[u] * b[v]; for (int k = 0; k < 4; k++) o[k] += w * c[k]; } }
    for (int k = 0; k < 4; k++) { float v = o[k]; out[k] = v < 0 ? 0 : v > 255 ? 255 : v; } if (out[3] < 250) { out[3] = 255; } return 2; }
  if (n && ws > (force ? 0 : .12f)) { float k = C[3] > 60 * ws ? 255.f / C[3] : 1 / ws; for (int e = 0; e < 3; e++) { float v = C[e] * k; out[e] = v > 255 ? 255 : v; } out[3] = 255; return C[3] > 60 * ws ? 1 : 0; }
  return 0; }
static int find(const Src *s, int t, const float *w, const float *PT, float *out) {
  if (!s->vis[t]) return 0; float P[3]; int q = 0; float o[4];
  if (KD[t] == 2) { q = look(s, t, PT, 1, out, 0); if (q == 2) return 2; }
  if (KD[t] == 0) return look(s, t, PT, 1, out, 0);
  at(s->X, t, w, P); int r = look(s, t, P, 0, o, 0); if (r > q) { memcpy(out, o, 16); q = r; } return q; }

// one picture (window x0..x1, y0..y1) at share u between key A and key B; same = the camera did not move. hole counts samples nobody has seen.
int warp(int w_, int h_, int ss, int x0, int y0, int x1, int y1, const int *T, const int *ob, const uint8_t *kind, const uint8_t *mt, const float *X, const float *S, const int *id, const Src *A, const Src *B, float u, int same, float *out, uint8_t *hole) {
  W = w_; H = h_; TR = T; OB = ob; KD = kind; MT = mt; int w = x1 - x0, h = y1 - y0, tot = 0;
  for (int j = 0; j < h; j++) for (int i = 0; i < w; i++) {
    float *o = out + 4 * ((size_t)j * w + i); int t[4], still = 1, one = 1; o[0] = o[1] = o[2] = o[3] = 0; hole[(size_t)j * w + i] = 0;
    for (int k = 0; k < 4; k++) { t[k] = id[(size_t)(j * ss + (k >> 1)) * w * ss + i * ss + (k & 1)]; if (t[k] >= 0 && KD[t[k]]) still = 0; if (k && ((t[k] < 0) != (t[0] < 0) || (t[k] >= 0 && t[0] >= 0 && (OB[t[k]] != OB[t[0]] || MT[t[k]] != MT[t[0]])))) one = 0; }
    size_t p = (size_t)(y0 + j) * W + x0 + i;
    if (same && still) {                                                          // nothing moves here: the pixel itself, unless something else covered it in a key
      int a = 1, b = 1; for (int dj = -1; dj <= 1; dj++) for (int di = -1; di <= 1; di++) { int v = y0 + j + dj, c = x0 + i + di; if (v < 0 || c < 0 || v >= H || c >= W) continue; size_t q = (size_t)v * W + c; if (A->id[q] >= 0 && KD[A->id[q]]) a = 0; if (B->id[q] >= 0 && KD[B->id[q]]) b = 0; }
      if (a || b) { float k = a && b ? u : a ? 0 : 1; const float *c = A->P + 4 * p, *d = B->P + 4 * p; for (int e = 0; e < 4; e++) o[e] = c[e] * (1 - k) + d[e] * k; continue; } }
    if (t[0] < 0 && one) continue;
    int n = one ? 1 : 4;
    for (int k = 0; k < n; k++) {
      if (t[k] < 0) continue; float bw[3], PT[3], a[4], b[4]; float sx = x0 + i + (one ? .5f : (.5f + (k & 1)) / ss), sy = y0 + j + (one ? .5f : (.5f + (k >> 1)) / ss); bary(S, t[k], sx, sy, bw); at(X, t[k], bw, PT);
      int qa = find(A, t[k], bw, PT, a), qb = find(B, t[k], bw, PT, b); float ka = 0, kb = 0; if (qa == 2 || qb == 2) { ka = qa == 2 ? 1 - u : 0; kb = qb == 2 ? u : 0; } else { ka = qa ? 1 - u : 0; kb = qb ? u : 0; }
      if (ka + kb <= 0) { hole[(size_t)j * w + i] += 4 / n; tot += 4 / n; continue; }
      float g = 1.f / (ka + kb) / n; for (int e = 0; e < 4; e++) o[e] += g * (ka * (ka ? a[e] : 0) + kb * (kb ? b[e] : 0)); }
    int hs = hole[(size_t)j * w + i]; if (hs && hs < 4 && n == 4) { int m = 0; for (int k = 0; k < 4; k++) m += 1; float g = (float)m / (m - hs); for (int e = 0; e < 4; e++) o[e] = fminf(255, o[e] * g); }
  }
  return tot; }

// small holes take the colour of their neighbours
void fill(float *P, uint8_t *hole, int w, int h, int it) {
  uint8_t *m = malloc((size_t)w * h); for (size_t i = 0; i < (size_t)w * h; i++) m[i] = hole[i] >= 4;
  for (int n = 0; n < it; n++) { int left = 0; uint8_t *k = malloc((size_t)w * h); memcpy(k, m, (size_t)w * h);
    for (int j = 0; j < h; j++) for (int i = 0; i < w; i++) { if (!m[(size_t)j * w + i]) continue; float c[4] = {0, 0, 0, 0}; int q = 0; for (int dj = -1; dj <= 1; dj++) for (int di = -1; di <= 1; di++) { int a = i + di, b = j + dj; if (a < 0 || b < 0 || a >= w || b >= h || m[(size_t)b * w + a]) continue; for (int e = 0; e < 4; e++) c[e] += P[4 * ((size_t)b * w + a) + e]; q++; }
      if (q) { for (int e = 0; e < 4; e++) P[4 * ((size_t)j * w + i) + e] = c[e] / q; k[(size_t)j * w + i] = 0; } else left = 1; }
    memcpy(m, k, (size_t)w * h); free(k); if (!left) break; }
  free(m); }
