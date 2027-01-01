/* =====================================================================
   نور و جنس: سایه‌ی نرم، برقِ پلاستیک و فلز و چینی، و پرداخت آخر تصویر
   (سایه‌ی گوشه‌ها، درخشش، محو شدن پشت صحنه، رنگ). گوشی ضعیف از همین‌جا سبک می‌شود
   ===================================================================== */
'use strict';
const Look = {
  uEnv: { value: null }, uRim: { value: new THREE.Color('#ffe9d8') }, uTime: { value: 0 }, uDay: { value: 1 }, uHour: { value: 0 }, uShade: { value: new THREE.Color('#7a3a5c') },
};
{ // سایه: شانزده نمونه روی یک مارپیچ که برای هر پیکسل کمی می‌چرخد؛ لبه‌ها نرم می‌شوند
  const K = THREE.ShaderChunk, s = K.shadowmap_pars_fragment, a = s.indexOf('float getShadow('), b = s.indexOf('vec2 cubeToUV');
  K.shadowmap_pars_fragment = s.slice(0, a) + `
  float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
    shadowCoord.xyz /= shadowCoord.w; shadowCoord.z += shadowBias; vec2 q = abs( shadowCoord.xy - .5 ); if ( max( q.x, q.y ) > .5 || shadowCoord.z > 1. ) return 1.;
    float a = fract( 52.9829189 * fract( dot( gl_FragCoord.xy, vec2( .06711056, .00583715 ) ) ) ) * 6.2831853, s = 0.; vec2 px = shadowRadius / shadowMapSize;
    for ( int i = 0; i < SOFT; i ++ ) { float f = float( i ), r = sqrt( ( f + .5 ) / float( SOFT ) ), t = a + f * 2.3999632; s += texture2DCompare( shadowMap, shadowCoord.xy + vec2( cos( t ), sin( t ) ) * r * px, shadowCoord.z ); }
    return s / float( SOFT );
  }
  ` + s.slice(b);
  K.shadowmap_pars_fragment = '#define SOFT 14\n' + K.shadowmap_pars_fragment;
}
/* چیزی که در برقِ وسایل دیده می‌شود: یک اتاق روشن با چند پنجره پشت سر ما */
{
  const c = document.createElement('canvas'), w = c.width = 512, h = c.height = 256, g = c.getContext('2d'), grad = (y0, y1, ...s) => { const q = g.createLinearGradient(0, y0, 0, y1); s.forEach(([k, v]) => q.addColorStop(k, v)); return q; };
  g.fillStyle = grad(0, h, [0, '#d8e6f4'], [.3, '#b9b0b4'], [.5, '#8d7674'], [.56, '#6a4a48'], [1, '#4a2f33']); g.fillRect(0, 0, w, h);
  const soft = (x, y, ww, hh, col, b) => { g.save(); g.filter = `blur(${b}px)`; g.fillStyle = col; g.fillRect(x, y, ww, hh); g.restore(); };
  soft(300, 40, 74, 58, '#ffffff', 5); soft(396, 48, 56, 48, '#fff4e0', 5); soft(150, 34, 60, 40, '#eaf4ff', 7); soft(20, 54, 60, 40, '#ffe9cc', 9); soft(0, 118, 512, 8, '#c9a89c', 6); soft(330, 160, 120, 22, '#c98a6a', 12);
  g.fillStyle = 'rgba(90,60,70,.6)'; g.fillRect(335, 36, 4, 66); g.fillRect(296, 66, 82, 4); // قاب پنجره
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; Look.uEnv.value = t;
}
/* جنسِ هر رنگ: [برق، فلز]. رنگ‌هایی که این‌جا نیستند، پلاستیکِ براق‌اند مگر سازنده چیز دیگری بگوید */
const STUFF = { plastic: [.5, 0], matte: [.1, 0], cloth: [.02, 0], skin: [.26, 0], wood: [.24, 0], china: [.86, 0], gold: [.72, 1], brass: [.78, .38], tin: [.8, .42], steel: [.78, 1], wet: [.95, 0], leaf: [.34, 0], hair: [.42, 0], paper: [.05, 0] };
const SHINE = {}; for (const [k, v] of [['steel', '#cfd8e2 #9fb0c2 #d5dee6 #8fa1ae #aebcc6 #6d7f8c #8d9eaa #9fb0b8 #dfe6ee'], ['gold', '#ffcf33 #ffc928 #ffc845 #c98a1a #ffd24d'], ['skin', '#ffd9bb #f0b88c'], ['hair', '#5a2a18 #4a342c #3a2822']]) for (const c of v.split(' ')) SHINE[c] = STUFF[k];
/* به هر متریالِ مات، برق و لبه‌ی روشن و سایه‌ی رنگی می‌دهد */
function look(m, o = {}) {
  const old = m.onBeforeCompile, own = Object.prototype.hasOwnProperty.call(m, 'onBeforeCompile'), G = { uG: { value: new THREE.Vector2(...(o.st ? STUFF[o.st] : [o.g || 0, o.m || 0])) } }; m.look = G;
  m.onBeforeCompile = function (s, r) {
    if (own) old.call(m, s, r); Object.assign(s.uniforms, Look, G);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 aG; varying vec2 vG;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvG = aG;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D uEnv; uniform vec2 uG; uniform vec3 uRim, uShade; varying vec2 vG;').replace('#include <envmap_fragment>', `
    { vec3 V = normalize( vViewPosition ), N = normal; float nv = saturate( dot( N, V ) ), g = max( vG.x, uG.x ), mt = max( vG.y, uG.y ), fr = pow( 1. - nv, 5. ), lit = 0.; vec3 sp = vec3( 0. );
      #if NUM_DIR_LIGHTS > 0
        vec3 L = directionalLights[ 0 ].direction, C = directionalLights[ 0 ].color; float nl = saturate( dot( N, L ) ); lit = saturate( reflectedLight.directDiffuse.g / max( 1e-4, diffuseColor.g * RECIPROCAL_PI * C.g * nl ) );
        float e = exp2( 3. + g * 7.5 ); sp = C * lit * nl * pow( saturate( dot( N, normalize( V + L ) ) ), e ) * ( e + 8. ) * .0045 * smoothstep( .04, .4, g );
        outgoingLight = mix( outgoingLight, outgoingLight * ( .55 + 1.1 * diffuseColor.rgb / max( .12, max( diffuseColor.r, max( diffuseColor.g, diffuseColor.b ) ) ) * .82 ), .55 * ( 1. - lit * nl ) ); // سایه‌ها پررنگ‌ترند، نه خاکستری
      #endif
      vec3 R = inverseTransformDirection( reflect( - V, N ), viewMatrix ), E = textureLod( uEnv, equirectUv( R ), ( 1. - g ) * 6. ).rgb; E += max( E - .62, 0. ) * 3.2;
      outgoingLight = mix( outgoingLight, E * ( diffuseColor.rgb * 1.25 + .03 ), mt * .82 ) + E * ( .035 + .5 * fr ) * g * ( 1. - mt ) + sp * mix( vec3( 1. ), diffuseColor.rgb, mt );
      vec3 W = inverseTransformDirection( N, viewMatrix ); outgoingLight += uRim * diffuseColor.rgb * pow( 1. - nv, 2.6 ) * ( .35 + .65 * saturate( W.y + .3 ) ) * .42;
    }`);
  };
  const key = o.key || ''; const ck = Object.prototype.hasOwnProperty.call(m, 'customProgramCacheKey') ? m.customProgramCacheKey.bind(m) : () => ''; m.customProgramCacheKey = () => 'look' + key + ck(); return m;
}
const lam = (p, o) => look(new THREE.MeshLambertMaterial(p), o);

/* پرداخت آخر: صحنه روی یک تصویرِ میانی کشیده می‌شود، بعد سایه‌ی گوشه‌ها، درخشش و رنگ */
const Film = {
  on: false, ao: true, g: { bloom: .1, sat: 1.1, con: .1, vig: .22, exp: 1, dof: 0, near: 3, far: 9, tint: [1, 1, 1] },
  init() {
    if (!renderer.capabilities.isWebGL2 || !(renderer.extensions.has('EXT_color_buffer_float') || renderer.extensions.has('EXT_color_buffer_half_float'))) return;
    const T = THREE, vs = 'varying vec2 v; void main(){ v = position.xy * .5 + .5; gl_Position = vec4( position.xy, 0., 1. ); }', mk = (fs, u, def) => new T.ShaderMaterial({ vertexShader: vs, fragmentShader: 'varying vec2 v; ' + fs, uniforms: u, depthTest: false, depthWrite: false, defines: def || {} });
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3)); this.q = new T.Mesh(g, null); this.q.frustumCulled = false; this.s = new T.Scene(); this.s.add(this.q); this.c = new T.Camera();
    const U = v => ({ value: v }); this.u = { t: U(null), t2: U(null), d: U(null), px: U(new T.Vector2()), P: U(new T.Vector4()), k: U(1), G: U(new T.Vector4()), H: U(new T.Vector4()), tint: U(new T.Vector3(1, 1, 1)), ao: U(null), gl: U(null), bl: U(null), F: U(new T.Vector4()) };
    const lz = 'uniform sampler2D d; uniform vec4 P; float lz( vec2 u ){ return P.z * P.w / ( P.w - texture2D( d, u ).x * ( P.w - P.z ) ); } vec3 at( vec2 u ){ float z = lz( u ); return vec3( ( u * 2. - 1. ) * P.xy * z, - z ); }';
    this.m = {
      ao: mk(`uniform vec2 px; ${lz} void main(){ vec3 p = at( v ); if ( - p.z > 40. ){ gl_FragColor = vec4( 1. ); return; }
        vec3 a = at( v + vec2( px.x, 0. ) ) - p, b = p - at( v - vec2( px.x, 0. ) ), c = at( v + vec2( 0., px.y ) ) - p, e = p - at( v - vec2( 0., px.y ) ); vec3 n = normalize( cross( abs( a.z ) < abs( b.z ) ? a : b, abs( c.z ) < abs( e.z ) ? c : e ) );
        float R = .42, r = R * .5 / ( P.y * - p.z ), ph = fract( 52.9829189 * fract( dot( gl_FragCoord.xy, vec2( .06711056, .00583715 ) ) ) ) * 6.2831853, o = 0.; vec2 as = vec2( P.y / P.x, 1. );
        for ( int i = 0; i < 11; i ++ ){ float f = ( float( i ) + .6 ) / 11., t = ph + float( i ) * 2.3999632; vec3 q = at( v + vec2( cos( t ), sin( t ) ) * as * r * f ) - p; float l = dot( q, q ); o += max( 0., dot( q, n ) - .004 * - p.z ) / ( l + .006 ) * max( 0., 1. - l / ( R * R ) ) * f; }
        gl_FragColor = vec4( clamp( 1. - o * .098, 0., 1. ), 0., 0., 1. ); }`, this.u),
      soft: mk(`uniform sampler2D t; uniform vec2 px; ${lz} void main(){ float z = lz( v ), s = 0., w = 0.; for ( int i = -2; i < 2; i ++ ) for ( int j = -2; j < 2; j ++ ){ vec2 u = v + ( vec2( float( i ), float( j ) ) + .5 ) * px; float k = max( .02, 1. - abs( lz( u ) - z ) * 9. ); s += texture2D( t, u ).x * k; w += k; } gl_FragColor = vec4( s / w, 0., 0., 1. ); }`, this.u),
      down: mk(`uniform sampler2D t; uniform vec2 px; void main(){ vec3 a = texture2D( t, v + px * vec2( -1., -1. ) ).rgb, b = texture2D( t, v + px * vec2( 1., -1. ) ).rgb, c = texture2D( t, v + px * vec2( -1., 1. ) ).rgb, e = texture2D( t, v + px ).rgb, m = texture2D( t, v ).rgb; gl_FragColor = vec4( min( ( a + b + c + e ) * .2 + m * .2, vec3( 24. ) ), 1. ); }`, this.u),
      up: mk(`uniform sampler2D t, t2; uniform vec2 px; uniform float k; void main(){ vec3 s = texture2D( t, v ).rgb * 4.; s += ( texture2D( t, v + vec2( px.x, 0. ) ).rgb + texture2D( t, v - vec2( px.x, 0. ) ).rgb + texture2D( t, v + vec2( 0., px.y ) ).rgb + texture2D( t, v - vec2( 0., px.y ) ).rgb ) * 2.; s += texture2D( t, v + px ).rgb + texture2D( t, v - px ).rgb + texture2D( t, v + vec2( px.x, - px.y ) ).rgb + texture2D( t, v + vec2( - px.x, px.y ) ).rgb; gl_FragColor = vec4( mix( texture2D( t2, v ).rgb, s / 16., k ), 1. ); }`, this.u),
      out: mk(`uniform sampler2D t, ao, gl, bl; uniform vec4 G, H, F; uniform vec3 tint; ${lz}
        void main(){ vec3 c = texture2D( t, v ).rgb; float a = 1.;
        #ifdef AO
          a = texture2D( ao, v ).x; c *= mix( vec3( .30, .13, .24 ), vec3( 1. ), a );
        #endif
        vec3 b = texture2D( gl, v ).rgb; if ( F.x > 0. ){ float z = lz( v ), q = smoothstep( F.y, F.z, z ) * F.x; c = mix( c, texture2D( bl, v ).rgb, q ); }
        c = c * ( 1. - G.x * .5 ) + b * G.x + max( b - .9, 0. ) * G.x * 2.2; c *= H.x * tint;
        float l = dot( c, vec3( .2126, .7152, .0722 ) ); c = max( vec3( 0. ), mix( vec3( l ), c, G.y ) ); vec3 x = max( c - .62, 0. ); c = min( c, .62 ) + .38 * ( 1. - exp( - x / .38 ) ); // نورهای تند نرم جمع می‌شوند
        c = mix( c, c * c * ( 3. - 2. * c ), G.z ); vec2 e = v - vec2( .5, .52 ); c *= 1. - G.w * smoothstep( .12, .62, dot( e, e ) * 1.5 );
        c = mix( c * 12.92, 1.055 * pow( max( c, 1e-4 ), vec3( 1. / 2.4 ) ) - .055, step( .0031308, c ) ); c += ( fract( sin( dot( gl_FragCoord.xy, vec2( 12.9898, 78.233 ) ) ) * 43758.5453 ) - .5 ) / 255.; gl_FragColor = vec4( c, 1. ); }`, this.u, { AO: 1 }),
    };
    this.on = true; try { if (!this.check()) this.on = false; } catch (e) { this.on = false; } this.wipe();
  },
  /* یک امتحان کوچک: اگر گوشی این‌جور تصویرِ میانی را درست نمی‌کشد، بازی بی‌پرداخت و سالم می‌ماند */
  check() {
    const T = THREE, sc = new T.Scene(), c = new T.PerspectiveCamera(40, 1, .2, 60), to = new T.WebGLRenderTarget(16, 16, { depthBuffer: false }), px = new Uint8Array(16 * 16 * 4), gl = renderer.getContext(); sc.background = new T.Color(.2, .2, .2); const m = new T.Mesh(new T.PlaneGeometry(2, 2), new T.MeshBasicMaterial({ color: new T.Color(.5, .3, .1) })); m.position.z = -4; sc.add(m); while (gl.getError()) {}
    this.size(32, 32); this.draw(sc, c, to); renderer.readRenderTargetPixels(to, 0, 0, 16, 16, px); renderer.setRenderTarget(null); const i = (8 * 16 + 8) * 4, ok = gl.getError() === 0 && px[i] > 130 && px[i] < 235 && px[i + 1] > 90 && px[i + 1] < px[i] && px[i + 2] < px[i + 1]; to.dispose(); m.geometry.dispose(); m.material.dispose(); return ok;
  },
  wipe() { for (const k of ['rt', 'a1', 'a2', 'd1', 'd2', 'd3', 'd4', 'u3', 'u2', 'u1']) if (this[k]) { if (this[k].depthTexture) this[k].depthTexture.dispose(); this[k].dispose(); this[k] = null; } },
  size(W, H) {
    if (!this.on) return; this.wipe();
    const T = THREE, v = renderer.getDrawingBufferSize(new T.Vector2()), w = W || v.x, h = H || v.y, mk = (d, o = {}) => new T.WebGLRenderTarget(Math.max(2, Math.ceil(w / d)), Math.max(2, Math.ceil(h / d)), { type: T.HalfFloatType, depthBuffer: false, generateMipmaps: false, ...o });
    this.rt = mk(1, { depthBuffer: true, samples: renderer.getPixelRatio() > 1.8 ? 2 : 4, depthTexture: new T.DepthTexture(w, h, T.UnsignedIntType) }); this.a1 = mk(2, { type: T.UnsignedByteType }); this.a2 = mk(2, { type: T.UnsignedByteType }); this.d1 = mk(2); this.d2 = mk(4); this.d3 = mk(8); this.d4 = mk(16); this.u3 = mk(8); this.u2 = mk(4); this.u1 = mk(2);
  },
  pass(m, to) { this.q.material = m; renderer.setRenderTarget(to); renderer.render(this.s, this.c); },
  draw(sc = scene, cm = cam, to = null) {
    if (!this.on) { renderer.setRenderTarget(null); renderer.render(sc, cm); return; }
    if (!this.rt) this.size(); const u = this.u, m = this.m, G = this.g, px = r => u.px.value.set(1 / r.width, 1 / r.height), t = Math.tan(cm.fov * Math.PI / 360);
    renderer.setRenderTarget(this.rt); renderer.render(sc, cm); renderer.shadowMap.autoUpdate = false; u.d.value = this.rt.depthTexture; u.P.value.set(t * cm.aspect, t, cm.near, cm.far);
    if (this.ao) { px(this.rt); this.pass(m.ao, this.a1); u.t.value = this.a1.texture; px(this.a1); this.pass(m.soft, this.a2); u.ao.value = this.a2.texture; }
    const D = [this.rt, this.d1, this.d2, this.d3, this.d4]; for (let i = 1; i < 5; i++) { u.t.value = D[i - 1].texture; px(D[i - 1]); this.pass(m.down, D[i]); }
    let a = this.d4; for (const [d, e, k] of [[this.d3, this.u3, .62], [this.d2, this.u2, .6], [this.d1, this.u1, .55]]) { u.t.value = a.texture; u.t2.value = d.texture; u.k.value = k; px(a); this.pass(m.up, e); a = e; }
    u.t.value = this.rt.texture; u.gl.value = this.u1.texture; u.bl.value = this.u2.texture; u.G.value.set(G.bloom, G.sat, G.con, G.vig); u.H.value.set(G.exp, 0, 0, 0); u.F.value.set(G.dof, G.near, G.far, 0); u.tint.value.set(...G.tint);
    this.pass(m.out, to); renderer.shadowMap.autoUpdate = true;
  },
  /* پله‌های سبک شدن */
  drop(k) { if (!this.on) return; if (k >= 2 && this.ao) { this.ao = false; this.m.out.defines = {}; this.m.out.needsUpdate = true; } if (k >= 3) this.on = false; },
};
