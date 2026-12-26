#include <stdint.h>
#include <stddef.h>
// soft shadow of the model on the sky: img *= 1 - sh*(255-m)*k*w
void shade(uint8_t *im, const uint8_t *m, const uint8_t *sh, int n) {
  for (int i = 0; i < n; i++) { int s = sh[i], a = 255 - m[i]; if (!s || !a) continue; int k = (s * a * 77 + 32768) >> 16;   // .30 * 256 = 77 -> k in 0..76 of 255
    im[3 * i] = im[3 * i] * (25500 - 45 * k) / 25500; im[3 * i + 1] = im[3 * i + 1] * (25500 - 65 * k) / 25500; im[3 * i + 2] = im[3 * i + 2] * (25500 - 85 * k) / 25500; } }
// premultiplied BGRA over BGR; returns first and last+1 row that holds something
void over(uint8_t *im, const uint8_t *o, int w, int h) {
  for (int y = 0; y < h; y++) { const uint8_t *p = o + (size_t)4 * w * y; uint8_t *q = im + (size_t)3 * w * y; const uint64_t *r = (const uint64_t *)p; int any = 0; for (int i = 0; i < w / 2; i++) if (r[i]) { any = 1; break; } if (!any) continue;
    for (int x = 0; x < w; x++, p += 4, q += 3) { int a = p[3]; if (!a) continue; int b = 255 - a; for (int c = 0; c < 3; c++) { int v = p[c] + (q[c] * b + 127) / 255; q[c] = v > 255 ? 255 : v; } } } }
// upper rows fade into the sky colour: row weights u (0..255), bg one BGR per row; the mask fades too
void topfade(uint8_t *im, uint8_t *m, const uint8_t *u, const uint8_t *bg, int w, int h) {
  for (int y = 0; y < h; y++) { int a = u[y], b = 255 - a; uint8_t *q = im + (size_t)3 * w * y, *k = m + (size_t)w * y; if (a == 255) continue; for (int x = 0; x < w; x++, q += 3) { for (int c = 0; c < 3; c++) q[c] = (q[c] * a + bg[3 * y + c] * b + 127) / 255; k[x] = k[x] * a / 255; } } }
