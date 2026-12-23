/* =========================================================
   KARSUKI — "restoration" hero (homepage only)
   Pointer X drives progress p: 0 = rusty car, 1 = finished 22B.
   Plain WebGL. No WebGL -> CSS wipe. Reduced motion -> split slider.
   Images are made by site-src/hero_images.py (see README there).
   ========================================================= */
(function () {
  "use strict";
  var hero = document.getElementById("hero");
  if (!hero || !hero.classList.contains("hero-r")) return;
  var $ = function (s) { return hero.querySelector(s); };
  var media = $(".hr-media"), poster = $(".hr-poster img"), slider = $(".hr-bar"), cue = $(".hr-cue"), divider = $(".hr-divider");
  var stages = [].slice.call(hero.querySelectorAll("[data-stage]"));
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var touch = window.matchMedia("(hover: none), (pointer: coarse)").matches;
  var clamp = function (v, a, b) { return v < a ? a : v > b ? b : v; };
  var smooth = function (a, b, v) { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };

  /* horizontal extent of the car in the full photo (0..1), used by the CSS wipe */
  var CAR_L = 0.44, CAR_R = 0.96;
  var EASE = 0.08;                       // follow speed per 60 fps frame
  var target = 0, p = 0, touched = false, hinting = false, lastInput = 0, visible = true, ready = false;
  var raf = 0, last = 0, draw = null, after = null;

  /* ---------- text + progress bar ---------- */
  function text(v) {
    var o = [1 - smooth(0.25, 0.32, v), smooth(0.30, 0.37, v) * (1 - smooth(0.59, 0.66, v)), smooth(0.64, 0.72, v)];
    stages.forEach(function (el, i) {
      el.style.opacity = o[i].toFixed(3);
      var mid = [0, 0.48, 1][i];
      el.style.transform = "translate3d(" + ((mid - v) * 46 * (1 - o[i])).toFixed(1) + "px,0,0)";
      el.style.pointerEvents = o[i] > 0.5 ? "" : "none";
    });
    slider.style.setProperty("--p", v.toFixed(4));
    slider.setAttribute("aria-valuenow", Math.round(v * 100));
  }

  function interacted() {
    lastInput = performance.now(); hinting = false;
    if (!touched) { touched = true; hero.classList.add("is-touched"); }
  }

  /* ---------- reduced motion: static split with a draggable divider ---------- */
  function loadAfter(cb) {
    var small = /-m\.(webp|jpg)/.test(poster.currentSrc || poster.src), webp = /\.webp/.test(poster.currentSrc || poster.src);
    var url = media.getAttribute("data-after").replace("{m}", small ? "-m" : "").replace("{x}", webp ? "webp" : "jpg");
    var im = new Image(); im.decoding = "async"; im.alt = media.getAttribute("data-alt-after");
    im.onload = function () { cb(im, small); }; im.src = url;
  }
  function addAfter(im) { im.className = "hr-after"; media.insertBefore(im, divider); after = im; }

  if (reduce) {
    hero.classList.add("is-split");
    var x = touch || window.innerWidth <= 880 ? 0.5 : 0.7;
    var split = function (v) {
      x = clamp(v, 0.02, 0.98);
      if (after) after.style.clipPath = "inset(0 0 0 " + (x * 100) + "%)";
      divider.style.left = (x * 100) + "%"; divider.setAttribute("aria-valuenow", Math.round(x * 100));
    };
    loadAfter(function (im) { addAfter(im); split(x); });
    split(x);
    var held = false;
    var at = function (e) { var r = media.getBoundingClientRect(); split((e.clientX - r.left) / r.width); };
    divider.addEventListener("pointerdown", function (e) { held = true; divider.setPointerCapture(e.pointerId); e.preventDefault(); });
    divider.addEventListener("pointermove", function (e) { if (held) at(e); });
    ["pointerup", "pointercancel"].forEach(function (n) { divider.addEventListener(n, function () { held = false; }); });
    divider.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") split(x - 0.04); else if (e.key === "ArrowRight") split(x + 0.04); else return;
      e.preventDefault();
    });
    return;
  }

  /* ---------- input ---------- */
  function setTarget(v) { target = clamp(v, 0, 1); wake(); }

  hero.addEventListener("pointermove", function (e) {
    if (e.pointerType === "touch") return;
    if (e.target.closest && e.target.closest(".hero-actions")) return;   // hold the picture while aiming at a button
    var r = hero.getBoundingClientRect();
    interacted();
    setTarget(((e.clientX - r.left) / r.width - 0.07) / 0.86);           // both ends reachable before the screen edge
  });

  var drag = null;
  hero.addEventListener("pointerdown", function (e) { if (e.pointerType === "touch") drag = { x: e.clientX, y: e.clientY, p: target, on: false }; });
  window.addEventListener("pointermove", function (e) {
    if (!drag || e.pointerType !== "touch") return;
    var dx = e.clientX - drag.x;
    if (!drag.on && Math.abs(dx) > 6 && Math.abs(dx) > Math.abs(e.clientY - drag.y)) { drag.on = true; drag.p = p; drag.x = e.clientX; dx = 0; }
    if (drag.on) { interacted(); setTarget(drag.p + dx / (window.innerWidth * 0.7)); }
  });
  ["pointerup", "pointercancel"].forEach(function (n) { window.addEventListener(n, function () { drag = null; }); });

  slider.addEventListener("keydown", function (e) {
    var k = { ArrowLeft: -0.05, ArrowDown: -0.05, ArrowRight: 0.05, ArrowUp: 0.05, Home: -1, End: 1 }[e.key];
    if (k === undefined) return;
    e.preventDefault(); interacted(); setTarget(target + k);
  });

  /* ---------- loop: sleeps when nothing changes or the hero is off screen ---------- */
  var hintT = 0, autoT = 0;
  function wake() { if (!raf && visible && !document.hidden) { last = performance.now(); raf = requestAnimationFrame(frame); } }

  function frame(now) {
    raf = 0;
    var dt = Math.min(now - last, 50); last = now;
    var live = false;
    if (hinting) {                                   // one-off invitation: 0 -> .35 -> 0
      hintT += dt / 2500; live = true;
      if (hintT >= 1) { hinting = false; target = 0; } else p = target = 0.35 * Math.pow(Math.sin(Math.PI * hintT), 2);
    } else if (ready && touch && !drag && now - lastInput > 3000) {   // phones: slow demo until touched
      if (!autoT) autoT = Math.acos(1 - 2 * clamp(target, 0, 1)) || 0.0001;
      autoT += dt / 1000 * (Math.PI / 5.5);
      target = clamp(0.5 - 0.56 * Math.cos(autoT), 0, 1); live = true;
    } else { autoT = 0; if (ready && touch) live = true; }
    var prev = p;
    if (!hinting) p += (target - p) * (1 - Math.pow(1 - EASE, dt / 16.67));
    if (Math.abs(target - p) < 0.0004) p = target; else live = true;
    text(p);
    var speed = dt ? Math.abs(p - prev) / dt * 1000 : 0;
    if (draw && draw(p, speed, dt)) live = true;
    if (live) wake();
  }

  if ("IntersectionObserver" in window) new IntersectionObserver(function (en) {
    visible = en[en.length - 1].isIntersecting; wake();
  }).observe(hero);
  document.addEventListener("visibilitychange", wake);
  window.addEventListener("resize", function () { if (draw) wake(); });

  function begin() {
    ready = true; hero.classList.add("is-ready");
    lastInput = performance.now();
    if (!touched) { hinting = true; }
    wake();
  }

  /* ---------- fallback: CSS wipe ---------- */
  function wipe() {
    var go = function (im) {
      if (!after) addAfter(im);
      var small = /-m\./.test(after.src), l = small ? 0.06 : CAR_L, r = small ? 0.97 : CAR_R;
      draw = function (v) {
        var edge = v <= 0 ? 0 : v >= 1 ? 1 : l + (r - l) * v;
        after.style.clipPath = "inset(0 " + ((1 - edge) * 100).toFixed(2) + "% 0 0)"; return false;
      };
      hero.classList.add("is-wipe"); begin();
    };
    loadAfter(go);
  }

  /* ---------- WebGL ---------- */
  var VS = "attribute vec2 a;varying vec2 v;void main(){v=a*.5+.5;v.y=1.-v.y;gl_Position=vec4(a,0.,1.);}";
  var FS = [
    "precision highp float;varying vec2 v;",
    "uniform sampler2D B,A,M;uniform vec4 R,C;uniform float p,heat;uniform vec2 px;",
    "float h(vec2 q){q=fract(q*vec2(123.34,456.21));q+=dot(q,q+45.32);return fract(q.x*q.y);}",
    "float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}",
    "void main(){",
    " vec2 piv=vec2(.70,.62),u=R.xy+v*R.zw;",                     // u: position in the full photo
    " u=piv+(u-piv)/(1.+.04*p);",
    " vec2 t=clamp((u-C.xy)/C.zw,0.,1.);",                        // t: position in the loaded crop
    " vec3 b=texture2D(B,t).rgb,a=texture2D(A,t).rgb;",
    " vec2 mu=vec2(u.x,clamp(u.y,.002,.998)*.5);",
    " float m=texture2D(M,mu).r,T=texture2D(M,mu+vec2(0.,.5)).r;",
    " vec2 g=u*vec2(1.778,1.);",
    " T+=(n(g*95.)-.5)*.055+(n(g*260.)-.5)*.03;",
    " float d=mix(-.10,1.50,clamp((p-.03)/.87,0.,1.))-T;",           // >0: already restored
    " float lum=dot(a,vec3(.30,.55,.15));",
    " float paint=smoothstep(.03,.16,a.b-a.r);",
    " vec3 steel=vec3(.90,.95,1.)*(pow(lum,.62)*1.22+.05+(n(vec2(g.x*30.,g.y*900.))-.5)*.05);",
    " vec3 fresh=mix(a,mix(a,steel,paint),1.-smoothstep(.17,.44,d));",   // bare steel before the paint
    " vec3 c=mix(b,fresh,smoothstep(-.006,.010,d));",
    " float e=exp(-abs(d-.004)*95.),w=exp(-abs(d)*34.);",
    " float on=smoothstep(0.,.06,p)*(1.-smoothstep(.62,.70,p));",
    " c=mix(c,c*vec3(.55,.42,.36),(1.-step(0.,d))*w*.6*on);",     // scorched rim
    " c+=(vec3(1.,.36,.07)*e*1.25+vec3(1.,.85,.55)*e*e*e*.9+vec3(.85,.13,.02)*w*.20)*on*heat;",
    " float s=smoothstep(.84,1.,p),sx=u.x+(u.y-.6)*.55;",          // sheen sweep
    " float band=exp(-pow((sx-mix(.40,1.10,s))/.030,2.))+.45*exp(-pow((sx-mix(.40,1.10,s)+.075)/.012,2.));",
    " c+=vec3(.75,.87,1.)*band*paint*(.10+lum*1.1)*step(.0001,s)*step(s,.9999);",
    " c=mix(b,c,m);",
    " float l=dot(c,vec3(.3,.59,.11));",
    " vec3 old=mix(vec3(l),c,.80)*vec3(1.03,.99,.93);",
    " vec3 rich=mix(vec3(l),c,1.13);rich=mix(rich,rich*rich*(3.-2.*rich),.16)*1.03;",
    " c=mix(c,old,smoothstep(0.,.10,p)*(1.-smoothstep(.1,.55,p)));",
    " c=mix(c,rich,smoothstep(.5,1.,p));",
    " gl_FragColor=vec4(c,1.);}"].join("\n");
  var PV = "attribute vec4 a;varying float k;uniform float d;void main(){k=a.z;gl_Position=vec4(a.xy,0.,1.);gl_PointSize=a.w*d;}";
  var PF = "precision mediump float;varying float k;void main(){vec2 q=gl_PointCoord-.5;float r=exp(-dot(q,q)*22.);gl_FragColor=vec4(mix(vec3(1.,.25,.03),vec3(1.,.86,.55),k)*r*min(k*1.6,1.),1.);}";

  function webgl(bImg, aImg, mImg, small) {
    var cv = document.createElement("canvas"); cv.className = "hr-canvas"; cv.setAttribute("aria-hidden", "true");
    var opt = { alpha: false, antialias: false, depth: false, powerPreference: "high-performance" };
    var gl = cv.getContext("webgl", opt) || cv.getContext("experimental-webgl", opt);
    if (!gl) return false;
    function prog(vs, fs) {
      var P = gl.createProgram();
      [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].forEach(function (s) {
        var o = gl.createShader(s[0]); gl.shaderSource(o, s[1]); gl.compileShader(o); gl.attachShader(P, o);
        if (!gl.getShaderParameter(o, gl.COMPILE_STATUS) && window.console) console.warn("hero:", gl.getShaderInfoLog(o));
      });
      gl.linkProgram(P); return gl.getProgramParameter(P, gl.LINK_STATUS) ? P : null;
    }
    var main = prog(VS, FS), pts = prog(PV, PF);
    if (!main || !pts) return false;
    var U = {}; ["B", "A", "M", "R", "C", "p", "heat"].forEach(function (k) { U[k] = gl.getUniformLocation(main, k); });
    var quad = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, quad);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    var pbuf = gl.createBuffer(), la = gl.getAttribLocation(main, "a"), lp = gl.getAttribLocation(pts, "a"), ud = gl.getUniformLocation(pts, "d");
    gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
    [bImg, aImg, mImg].forEach(function (im, i) {
      gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, im);
      [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T].forEach(function (k) { gl.texParameteri(gl.TEXTURE_2D, k, gl.CLAMP_TO_EDGE); });
      [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER].forEach(function (k) { gl.texParameteri(gl.TEXTURE_2D, k, gl.LINEAR); });
    });

    /* car pixels bucketed by dissolve order: sparks start where the front is right now */
    var SW = 224, SH = 126, buckets = []; for (var i = 0; i < 64; i++) buckets.push([]);
    try {
      var c2 = document.createElement("canvas"); c2.width = SW; c2.height = SH * 2;
      var x2 = c2.getContext("2d"); x2.drawImage(mImg, 0, 0, SW, SH * 2);
      var px = x2.getImageData(0, 0, SW, SH * 2).data;
      for (var y = 0; y < SH; y++) for (var xx = 0; xx < SW; xx++)
        if (px[(y * SW + xx) * 4] > 200) buckets[Math.min(63, px[((y + SH) * SW + xx) * 4] >> 2)].push((xx + 0.5) / SW, (y + 0.5) / SH);
    } catch (err) { /* no sparks */ }

    var crop = small ? [0.392, 0, 0.608, 1] : [0, 0, 1, 1];
    var IA = small ? 1792 * 0.608 / 1008 : 1792 / 1008;          // aspect ratio of the loaded file
    if (bImg.naturalWidth) IA = bImg.naturalWidth / bImg.naturalHeight;
    var R = [0, 0, 1, 1], W = 0, H = 0, dpr = 1;
    function size() {
      var w = media.clientWidth, h = media.clientHeight; if (!w || !h) return;
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      var k = Math.min(1, 2000 / (w * dpr)); dpr *= k;
      var cw = Math.round(w * dpr), ch = Math.round(h * dpr);
      if (cw === W && ch === H) return;
      W = cv.width = cw; H = cv.height = ch; gl.viewport(0, 0, W, H);
      /* same crop as CSS object-fit: cover + object-position */
      var op = getComputedStyle(poster).objectPosition.split(" "), fx = parseFloat(op[0]) / 100, fy = parseFloat(op[1]) / 100;
      var ar = w / h, vw = Math.min(1, ar / IA), vh = Math.min(1, IA / ar);
      var ox = (1 - vw) * fx, oy = (1 - vh) * fy;
      R = [crop[0] + ox * crop[2], crop[1] + oy * crop[3], vw * crop[2], vh * crop[3]];
    }

    var sparks = [], heat = 0.55, owed = 0, buf = new Float32Array(4 * 140);
    function emit(v, speed, dt) {
      if (v < 0.08 || v > 0.63 || speed < 0.02) return;
      owed += Math.min(speed * 130, 70) * dt / 1000;
      var f = clamp((v - 0.03) / 0.87, 0, 1) * 1.60 - 0.10, b = buckets[clamp(Math.round(f * 63), 0, 63)];
      while (owed >= 1) {
        owed--; if (!b.length || sparks.length >= 140) continue;
        var j = (Math.random() * b.length / 2 | 0) * 2, an = -Math.PI * (0.15 + 0.7 * Math.random()), sp = 0.05 + 0.16 * Math.random();
        sparks.push({ x: b[j], y: b[j + 1], vx: Math.cos(an) * sp * 0.7, vy: Math.sin(an) * sp, t: 0, l: 0.35 + Math.random() * 0.55, s: 2.2 + Math.random() * 3 });
      }
    }

    draw = function (v, speed, dt) {
      size();
      heat += ((0.5 + Math.min(speed * 1.1, 0.75)) - heat) * Math.min(1, dt / 160);
      gl.useProgram(main); gl.disable(gl.BLEND);
      gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.enableVertexAttribArray(la); gl.vertexAttribPointer(la, 2, gl.FLOAT, false, 0, 0);
      gl.uniform1i(U.B, 0); gl.uniform1i(U.A, 1); gl.uniform1i(U.M, 2);
      gl.uniform4fv(U.R, R); gl.uniform4fv(U.C, crop); gl.uniform1f(U.p, v); gl.uniform1f(U.heat, heat);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
      emit(v, speed, dt);
      if (sparks.length) {
        var q = 0, z = 1 + 0.04 * v, s = dt / 1000;
        sparks = sparks.filter(function (o) {
          o.t += s; if (o.t > o.l) return false;
          o.vy += 0.42 * s; o.x += o.vx * s; o.y += o.vy * s;
          var X = (0.70 + (o.x - 0.70) * z - R[0]) / R[2], Y = (0.62 + (o.y - 0.62) * z - R[1]) / R[3], k = 1 - o.t / o.l;
          buf[q++] = X * 2 - 1; buf[q++] = 1 - Y * 2; buf[q++] = k; buf[q++] = o.s * (0.5 + k); return true;
        });
        gl.useProgram(pts); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.uniform1f(ud, dpr);
        gl.bindBuffer(gl.ARRAY_BUFFER, pbuf); gl.bufferData(gl.ARRAY_BUFFER, buf.subarray(0, q), gl.DYNAMIC_DRAW);
        gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 4, gl.FLOAT, false, 0, 0);
        gl.drawArrays(gl.POINTS, 0, q / 4);
      }
      return sparks.length > 0 || Math.abs(heat - 0.5) > 0.01;
    };
    cv.addEventListener("webglcontextlost", function (e) { e.preventDefault(); draw = null; cv.remove(); wipe(); });
    media.insertBefore(cv, divider);
    draw(p, 0, 16);
    begin();
    return true;
  }

  function hasGL() { try { var c = document.createElement("canvas"); return !!(window.WebGLRenderingContext && (c.getContext("webgl") || c.getContext("experimental-webgl"))); } catch (e) { return false; } }

  function start() {
    if (!hasGL()) { wipe(); return; }
    loadAfter(function (aImg, small) {
      var map = new Image();
      map.onload = function () { var ok = false; try { ok = webgl(poster, aImg, map, small); } catch (e) { if (window.console) console.warn("hero:", e); } if (!ok) { draw = null; wipe(); } };
      map.onerror = wipe;
      map.src = media.getAttribute("data-map");
    });
  }

  text(0);
  function boot() { if (poster.complete && poster.naturalWidth) start(); else poster.addEventListener("load", start, { once: true }); }
  if (document.readyState === "complete") boot(); else window.addEventListener("load", boot);
})();
