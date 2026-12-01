// otto_armonici.js - campioni A e B, nota, intonazione e armonici dei campioni, morph per voce, scala, registro,
// registrazione. Max 9, oggetto [js otto_armonici.js] (sintassi ES5).
//
// Ingresso: carica <A|B> <percorso> | caricato <A|B> | altezze <A|B> | radice <A|B> <Hz> | readscl <percorso>
//   | edo <n> | ambito <ottave> | nuovocaso | strike | param <nome> <val> | registra 1|0
// Uscite: 0 -> gen~ di sintesi (deg1..8, seed, mapA/B, rootA/B, srA/B, gainA/B, m1..m8, nfA/B, harmokA/B);
//         1 -> interfaccia; 2 -> sfrecord~ 8 (voci); 3 -> sfrecord~ 2 (mix); 4 -> buffer~ (route A B);
//         6 -> gen~ d'uscita (seed, strike, comp); 7 -> analisi FluCoMa (route A B: bang).
//
// Analisi al caricamento (30 nov 2026, seconda versione): il calcolo pesante lo fa FluCoMa in C++, su un thread a
// parte (@blocking 0), in catena: fluid.bufpitch~ (intonazione, 4096/256) -> fluid.bufsinefeature~ (128 picchi
// sinusoidali per finestra di 4096 ogni 2048, frequenza e ampiezza interpolate) -> fluid.bufloudness~ (RMS della
// finestra, senza K-weighting) -> "altezze X". Lo script pulisce l'intonazione e assegna i picchi agli armonici:
// per k = 1..32 il picco piu' forte entro +-3 % (almeno +-2 bin) da k volte la nota locale; quota di rumore =
// 1 - potenza degli armonici (somma a^2/2) / potenza della finestra. Buffer~ oa_X_harm: 33 valori per finestra.
// La prima versione faceva la FFT nello script: in [js] (SpiderMonkey 1.8.5) un file di 70 s bloccava Max.

autowatch = 1;
inlets = 1;
outlets = 8;

var NV = 8;
var scale = { name: "24-EDO", ratios: [] };
var ambitoOtt = 2.0;
var seedN = 1;
var params = {};
var gradi = [];
var reg = null;          // registrazione in corso: { file, t0, base }

// ------------------------------------------------------------------ scala
function log2(x) { return Math.log(x) / Math.LN2; }

function edo(n) {
    n = Math.max(1, Math.round(n));
    scale = { name: n + "-EDO", ratios: [] };
    for (var k = 1; k <= n; k++) scale.ratios.push(Math.pow(2, k / n));
    aggiorna();
    annota("scala", scale.name);
}

function parsePitch(tok) {
    if (tok === undefined || tok === null) return null;
    tok = String(tok).replace(/^\s+|\s+$/g, "");
    if (/^-?\d+\.\d*$|^-?\d*\.\d+$/.test(tok)) return Math.pow(2, parseFloat(tok) / 1200);   // cent
    var m = tok.match(/^(\d+)\/(\d+)$/);
    if (m) return parseInt(m[1], 10) / parseInt(m[2], 10);
    if (/^\d+$/.test(tok)) return parseInt(tok, 10);                                          // rapporto intero
    return null;
}

function parseScl(text) {
    var lines = String(text).split(/\r\n|\r|\n/);
    var real = [];
    for (var i = 0; i < lines.length; i++) if (!/^\s*!/.test(lines[i])) real.push(lines[i]);
    if (lines.length > 2 && real.length >= 2) {
        var desc = real[0].replace(/^\s+|\s+$/g, "");
        var n = parseInt(real[1], 10);
        var vals = [];
        for (var j = 2; j < real.length && vals.length < n; j++) {
            var tok = real[j].replace(/^\s+/, "").split(/\s+/)[0];
            if (tok === "") continue;
            var r = parsePitch(tok);
            if (r === null || r <= 0) throw new Error("valore non valido alla riga: " + real[j]);
            vals.push(r);
        }
        if (n > 0 && vals.length === n) return { name: desc || "scala senza nome", ratios: vals };
    }
    // ripiego: gli a capo si sono persi; cerco un intero N seguito da N valori di altezza
    var toks = String(text).split(/\s+/);
    for (var a = 0; a < toks.length; a++) {
        if (!/^\d+$/.test(toks[a])) continue;
        var nn = parseInt(toks[a], 10);
        if (nn < 1 || a + nn >= toks.length) continue;
        var vv = [];
        for (var b = 1; b <= nn; b++) {
            var rr = parsePitch(toks[a + b]);
            if (rr === null || rr <= 0) break;
            vv.push(rr);
        }
        if (vv.length === nn) return { name: "scala", ratios: vv };
    }
    throw new Error("testo .scl non riconosciuto");
}

function readscl() {
    var path = arrayfromargs(arguments).join(" ");
    var f = new File(path, "read");
    if (!f.isopen) { outlet(1, "scala", "ERRORE: non riesco ad aprire il file"); return; }
    var lines = [];
    while (f.position < f.eof) lines.push(f.readline(4096));
    f.close();
    try {
        scale = parseScl(lines.join("\n"));
    } catch (e) {
        outlet(1, "scala", "ERRORE: " + e.message);
        post("otto_armonici: " + e.message + "\n");
        return;
    }
    aggiorna();
    annota("scala", scale.name + " (" + path.split("/").pop() + ")");
    post("otto_armonici: scala " + scale.name + ", " + scale.ratios.length + " gradi\n");
}

// tutti i gradi della scala, in cent dalla fondamentale, su +-6 periodi
function tuttiIGradi() {
    var N = scale.ratios.length;
    var periodo = 1200 * log2(scale.ratios[N - 1]);
    if (!(periodo > 0)) periodo = 1200;
    var base = [0];
    for (var j = 0; j < N - 1; j++) base.push(1200 * log2(scale.ratios[j]));
    var tutti = [];
    for (var k = -6; k <= 6; k++)
        for (var i = 0; i < base.length; i++) tutti.push(base[i] + k * periodo);
    tutti.sort(function (x, y) { return x - y; });
    var uniq = [];
    for (var u = 0; u < tutti.length; u++)
        if (uniq.length === 0 || tutti[u] - uniq[uniq.length - 1] > 0.01) uniq.push(tutti[u]);
    return uniq;
}

function calcolaGradi() {
    var g = tuttiIGradi();
    var usato = {};
    var res = [];
    for (var i = 0; i < NV; i++) {
        var t = (i / (NV - 1) - 0.5) * ambitoOtt * 1200;
        var best = -1, bd = 1e12;
        for (var j = 0; j < g.length; j++) {
            if (usato[j]) continue;
            var d = Math.abs(g[j] - t);
            if (d < bd) { bd = d; best = j; }
        }
        usato[best] = 1;
        res.push(g[best]);
    }
    res.sort(function (x, y) { return x - y; });
    return res;
}

function aggiorna() {
    gradi = calcolaGradi();
    for (var i = 0; i < NV; i++) outlet(0, "deg" + (i + 1), gradi[i]);
    var testo = [];
    for (var k = 0; k < NV; k++) testo.push(Math.round(gradi[k]));
    outlet(1, "scala", scale.name);
    outlet(1, "gradi", "gradi (cent): " + testo.join("  "));
}

function ambito(o) {
    ambitoOtt = Math.max(0, o);
    aggiorna();
    annota("ambito", ambitoOtt);
}

function nuovocaso() {
    seedN += 1;
    outlet(0, "seed", seedN);
    outlet(6, "seed", seedN);
    scartiNuovi(seedN);
    inviaMorph();
    annota("seed", seedN);
}

// ------------------------------------------------------------------ registro dei parametri
function param(nome, v) {
    params[nome] = v;
    annota(nome, v);
    if (nome === "morph") { morphV = v; inviaMorph(); }
    if (nome === "spread") { spreadV = v; inviaMorph(); }
}

function annota(nome, v) {
    params[nome] = v;
    if (!reg) return;
    var t = (new Date().getTime() - reg.t0) / 1000;
    reg.file.writeline(t.toFixed(3) + "," + nome + "," + String(v).replace(/,/g, ";"));
}

function due(n) { return (n < 10 ? "0" : "") + n; }

function cartella() {
    var fp = this.patcher.filepath;
    if (!fp) return null;
    return fp.substring(0, fp.lastIndexOf("/") + 1) + "registrazioni/";
}

function registra(on) {
    if (on && !reg) {
        var dir = cartella();
        if (!dir) { post("otto_armonici: salva la patch prima di registrare\n"); return; }
        var d = new Date();
        var base = "otto_armonici_" + d.getFullYear() + "-" + due(d.getMonth() + 1) + "-" + due(d.getDate()) +
            "_" + due(d.getHours()) + due(d.getMinutes()) + due(d.getSeconds());
        var f = new File(dir + base + "_parametri.csv", "write", "TEXT");
        if (!f.isopen) { post("otto_armonici: non riesco a scrivere in " + dir + "\n"); return; }
        reg = { file: f, t0: new Date().getTime(), base: dir + base };
        f.writeline("tempo_s,parametro,valore");
        annota("scala", scale.name);
        annota("gradi_cent", gradi.join(" "));
        for (var k in params) if (params.hasOwnProperty(k) && k !== "scala" && k !== "gradi_cent") annota(k, params[k]);
        outlet(2, "samptype", "float32");
        outlet(2, "open", reg.base + "_voci.wav");
        outlet(3, "samptype", "float32");
        outlet(3, "open", reg.base + "_mix.wav");
        outlet(2, 1);
        outlet(3, 1);
        post("otto_armonici: registro in " + reg.base + "_voci.wav (8 canali) e _mix.wav\n");
    } else if (!on && reg) {
        outlet(2, 0);
        outlet(3, 0);
        annota("fine", 1);
        reg.file.close();
        post("otto_armonici: registrazione chiusa, parametri in " + reg.base + "_parametri.csv\n");
        reg = null;
    }
}



// ------------------------------------------------------------------ campioni
var SLOTS = ["A", "B"];
var camp = {};
for (var s0 = 0; s0 < 2; s0++) camp[SLOTS[s0]] = { path: "", root: 261.626, sr: 48000, ok: false, carico: 0 };

function chiama(b, nome) { return (typeof b[nome] === "function") ? b[nome]() : b[nome]; }

function carica(slot) {
    if (!camp[slot]) return;
    var path = arrayfromargs(arguments).slice(1).join(" ");
    camp[slot].path = path;
    camp[slot].carico += 1;
    var turno = camp[slot].carico;
    // prima di "replace": se buffer~ legge subito e avvisa, analizza() mette fatto = true e il ripiego non riparte
    camp[slot].fatto = false;
    outlet(1, "nome", slot, "carico " + path.split("/").pop() + "...");
    outlet(4, slot, "replace", path);
    var t = new Task(function () { if (camp[slot].carico === turno && !camp[slot].fatto) analizza(slot); }, this);
    t.schedule(1500);
}

function caricato(slot) {
    if (camp[slot] && camp[slot].path) analizza(slot);
}

function nomeNota(f) {
    var nomi = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"];
    var m = 69 + 12 * log2(f / 440);
    var n = Math.round(m);
    var c = Math.round((m - n) * 100);
    return nomi[((n % 12) + 12) % 12] + (Math.floor(n / 12) - 1) + (c >= 0 ? " +" : " ") + c + "c";
}

// YIN su un array di campioni (gia' ridotto), restituisce [f, aperiodicita'] o null
function yin(xs, W, srd, tmin, tmax) {
    var c = new Array(tmax + 2);
    var dsum = 0;
    c[0] = 1;
    for (var tau = 1; tau <= tmax + 1; tau++) {
        var d = 0;
        for (var j = 0; j < W; j++) { var e = xs[j] - xs[j + tau]; d += e * e; }
        dsum += d;
        c[tau] = dsum > 0 ? d * tau / dsum : 1;
    }
    var best = -1;
    for (var t2 = tmin; t2 <= tmax; t2++) {
        if (c[t2] < 0.15) {
            while (t2 + 1 <= tmax && c[t2 + 1] < c[t2]) t2++;
            best = t2;
            break;
        }
    }
    if (best < 0) {
        var mv = 1e9;
        for (var t3 = tmin; t3 <= tmax; t3++) if (c[t3] < mv) { mv = c[t3]; best = t3; }
        if (mv > 0.35) return null;
    }
    var a = c[best - 1], b = c[best], cc = c[best + 1];
    var den = a - 2 * b + cc;
    var sh = (den !== 0) ? 0.5 * (a - cc) / den : 0;
    if (Math.abs(sh) > 1) sh = 0;
    return [srd / (best + sh), b];
}

function stimaNota(nomeBuffer) {
    var b = new Buffer(nomeBuffer);
    var n = chiama(b, "framecount");
    var ms = chiama(b, "length");
    if (!(n > 4096) || !(ms > 0)) return null;
    var sr = n / (ms / 1000);
    var dec = Math.max(1, Math.round(sr / 24000));
    var srd = sr / dec;
    var W = 1024;
    var tmax = Math.min(Math.floor(srd / 50), 1000);
    var tmin = Math.max(2, Math.floor(srd / 2500));
    var need = (W + tmax + 2) * dec;
    var stime = [];
    var en = 0, nf = 0;
    for (var fi = 0; fi < 9; fi++) {
        var start = Math.floor(n * 0.2 + Math.max(0, n * 0.6 - need) * fi / 8);
        if (start + need > n) start = n - need;
        if (start < 0) break;
        var raw = b.peek(1, start, need);
        var xs = new Array(W + tmax + 2);
        var e2 = 0;
        for (var j = 0; j < W + tmax + 2; j++) {
            var s = 0;
            for (var d = 0; d < dec; d++) s += raw[j * dec + d];
            xs[j] = s / dec;
            if (j < W) e2 += xs[j] * xs[j];
        }
        if (Math.sqrt(e2 / W) < 0.001) { nf += 1; continue; }
        en += e2 / W;
        nf += 1;
        var r = yin(xs, W, srd, tmin, tmax);
        if (r) stime.push(r[0]);
    }
    var rms = nf ? Math.sqrt(en / nf) : 0;
    var gain = rms > 1e-5 ? Math.min(100, Math.max(0.01, 0.25 / rms)) : 1;
    if (stime.length < 3) return { root: null, sr: sr, n: n, stime: stime.length, gain: gain, rms: rms };
    stime.sort(function (x, y) { return x - y; });
    return { root: stime[Math.floor(stime.length / 2)], sr: sr, n: n, stime: stime.length, gain: gain, rms: rms };
}

function analizza(slot) {
    var r = stimaNota("oa_" + slot);
    var c = camp[slot];
    c.fatto = true;
    var file = c.path.split("/").pop();
    if (!r) {
        c.ok = false;
        outlet(1, "nome", slot, file + ": non riesco a leggerlo");
        mappa();
        return;
    }
    c.ok = true;
    c.sr = r.sr;
    outlet(0, "sr" + slot, r.sr);
    outlet(0, "gain" + slot, r.gain);
    c.gain = r.gain;
    if (r.root) {
        c.root = r.root;
        c.etichetta = file + " · " + (r.n / r.sr).toFixed(1) + " s · " + r.root.toFixed(1) + " Hz " + nomeNota(r.root) + " · " + (20 * Math.log(r.gain) / Math.LN10 >= 0 ? "+" : "") + (20 * Math.log(r.gain) / Math.LN10).toFixed(0) + " dB";
        if (slot === "A") outlet(1, "fond", r.root);
    } else {
        c.etichetta = file + " · nota non trovata: scrivila a mano (Hz)";
    }
    outlet(1, "nome", slot, c.etichetta + " · analisi degli armonici...");
    outlet(0, "root" + slot, c.root);
    outlet(1, "rad", slot, c.root);
    mappa();
    c.f0raw = null;
    outlet(0, "harmok" + slot, 0);
    outlet(7, slot, "bang");
    annota("campione_" + slot, file + " root " + c.root.toFixed(2) + " Hz sr " + Math.round(c.sr) + " guadagno " + (20 * Math.log(c.gain) / Math.LN10).toFixed(1) + " dB");
    post("otto_armonici: " + slot + " = " + file + ", nota " + c.root.toFixed(2) + " Hz (" + r.stime + " stime), " + Math.round(r.sr) + " Hz\n");
}

function radice(slot, hz) {
    if (!camp[slot] || !(hz > 0)) return;
    camp[slot].root = hz;
    outlet(0, "root" + slot, hz);
    annota("radice_" + slot, hz);
    if (camp[slot].f0raw) scriviCent(slot);
}

// traccia dell'intonazione: lettura da on_X_f0 (canale 1 Hz, canale 2 affidabilita'), pulizia, cent nel canale 1
var HOPF0 = 256;

function pulisci(hz, conf, root) {
    var n = hz.length, c = new Array(n), ok = new Array(n), i, j;
    for (i = 0; i < n; i++) {
        var v = (hz[i] > 0) ? 1200 * log2(hz[i] / root) : 9999;
        ok[i] = (conf[i] >= 0.5 && Math.abs(v) < 600);
        c[i] = ok[i] ? v : 0;
    }
    var prima = -1;
    for (i = 0; i < n; i++) if (ok[i]) { prima = i; break; }
    if (prima < 0) { for (i = 0; i < n; i++) c[i] = 0; return c; }
    for (i = 0; i < prima; i++) c[i] = c[prima];
    var last = prima;
    for (i = prima + 1; i < n; i++) {
        if (ok[i]) {
            for (j = last + 1; j < i; j++) c[j] = c[last] + (c[i] - c[last]) * (j - last) / (i - last);
            last = i;
        }
    }
    for (i = last + 1; i < n; i++) c[i] = c[last];
    var m = new Array(n);
    for (i = 0; i < n; i++) {
        var w = [];
        for (j = Math.max(0, i - 2); j <= Math.min(n - 1, i + 2); j++) w.push(c[j]);
        w.sort(function (x, y) { return x - y; });
        m[i] = w[Math.floor(w.length / 2)];
    }
    return m;
}

function scriviCent(slot) {
    var c = camp[slot];
    var cents = pulisci(c.f0raw, c.f0conf, c.root);
    c.cents = cents;
    var b = new Buffer("oa_" + slot + "_f0");
    if (cents.length) b.poke(1, 0, cents);
    var mn = 1e9, mx = -1e9;
    for (var k = 0; k < cents.length; k++) { if (cents[k] < mn) mn = cents[k]; if (cents[k] > mx) mx = cents[k]; }
    annota("intonazione_" + slot, Math.round(mn) + " .. " + Math.round(mx) + " cent");
    analizzaArmonici(slot);
    post("otto_armonici: intonazione di " + slot + " da " + Math.round(mn) + " a " + Math.round(mx) + " cent (" + cents.length + " finestre)\n");
}

function altezze(slot) {
    var c = camp[slot];
    if (!c) return;
    var b = new Buffer("oa_" + slot + "_f0");
    var n = chiama(b, "framecount");
    if (!(n > 0)) return;
    var hz = b.peek(1, 0, n), conf = b.peek(2, 0, n);
    if (typeof hz === "number") { hz = [hz]; conf = [conf]; }
    c.f0raw = hz;
    c.f0conf = conf;
    scriviCent(slot);
}

function mappa() {
    var a = camp.A.ok, b = camp.B.ok;
    var ma = a ? 0 : (b ? 1 : 0);
    var mb = b ? 1 : (a ? 0 : 1);
    outlet(0, "mapA", ma);
    outlet(0, "mapB", mb);
    if (!a && b) { outlet(0, "rootA", camp.B.root); outlet(0, "srA", camp.B.sr); outlet(0, "gainA", camp.B.gain || 1); }
    if (a && !b) { outlet(0, "rootB", camp.A.root); outlet(0, "srB", camp.A.sr); outlet(0, "gainB", camp.A.gain || 1); }
    annota("campioni", (a ? "A" : "") + (b ? "B" : ""));
}

// ------------------------------------------------------------------ morph per voce e Strike
var morphV = 0, spreadV = 0.25, scarti = [], nStrike = 0;

function scartiNuovi(sd) {
    var x = (sd * 7919 + 12345) % 2147483646 + 1;
    scarti = [];
    for (var i = 0; i < NV; i++) {
        for (var k = 0; k < 3; k++) x = (x * 16807) % 2147483647;
        scarti.push(x / 2147483647 - 0.5);
    }
}

function inviaMorph() {
    for (var i = 0; i < NV; i++) {
        var m = Math.max(0, Math.min(1, morphV + spreadV * scarti[i]));
        outlet(0, "m" + (i + 1), m);
    }
}

function strike() {
    nStrike += 1;
    outlet(0, "strike", nStrike);
    outlet(6, "strike", nStrike);
    annota("strike", nStrike);
}

function loadbang() {
    edo(24);
    scartiNuovi(seedN);
    inviaMorph();
    mappa();
    outlet(6, "comp", 0);
}

// ------------------------------------------------------------------ armonici
// I picchi sinusoidali e la potenza di ogni finestra li calcola FluCoMa (vedi l'intestazione); qui solo l'assegnazione.
var K = 32, NFFT = 4096, HOPH = 2048, NPICCHI = 128;
var LOUD_OFFSET = 0.691;   // fluid.bufloudness~ senza K-weighting = RMS in dB - 0,691 (verificato con la CLI)

function centLocale(c, campione) {
    if (!c.cents || !c.cents.length) return 0;
    var fr = campione / HOPF0;
    var n = c.cents.length;
    if (fr <= 0) return c.cents[0];
    if (fr >= n - 1) return c.cents[n - 1];
    var i0 = Math.floor(fr), w = fr - i0;
    return c.cents[i0] + (c.cents[i0 + 1] - c.cents[i0]) * w;
}

function canale(b, ch, n) {
    var v = b.peek(ch, 0, n);
    return (typeof v === "number") ? [v] : v;
}

// restituisce l'array delle ampiezze (finestre x 33) dai buffer~ oa_X_sf (frequenze), oa_X_sm (ampiezze), oa_X_ld
function armoniciDi(slot, c) {
    var bf = new Buffer("oa_" + slot + "_sf"), bm = new Buffer("oa_" + slot + "_sm"), bl = new Buffer("oa_" + slot + "_ld");
    var nf = chiama(bf, "framecount");
    if (!(nf > 0)) return null;
    var np = chiama(bf, "channelcount");
    if (!(np > 0)) np = NPICCHI;
    var nl = chiama(bl, "framecount");
    var sr = c.sr || 48000;
    var F = [], M = [], p;
    for (p = 0; p < np; p++) { F.push(canale(bf, p + 1, nf)); M.push(canale(bm, p + 1, nf)); }
    var L = (nl > 0) ? canale(bl, 1, nl) : [];
    var out = new Array(nf * (K + 1));
    var tolBin = 2 * sr / NFFT;
    for (var f = 0; f < nf; f++) {
        var base = f * (K + 1), k;
        for (k = 0; k <= K; k++) out[base + k] = 0;
        var f0 = c.root * Math.pow(2, centLocale(c, f * HOPH + NFFT / 2) / 1200);
        for (p = 0; p < np; p++) {
            var fq = F[p][f], a = M[p][f];
            if (!(fq > 0) || !(a > 0)) continue;
            var kk = Math.round(fq / f0);
            if (kk < 1 || kk > K) continue;
            var fk = kk * f0;
            if (fk >= sr * 0.45 || Math.abs(fq - fk) > Math.max(0.03 * fk, tolBin)) continue;
            if (a > out[base + kk - 1]) out[base + kk - 1] = a;
        }
        var harm = 0;
        for (k = 0; k < K; k++) harm += 0.5 * out[base + k] * out[base + k];
        var ld = (f < L.length) ? L[f] : -200;
        var pot = (ld > -200) ? Math.pow(10, (ld + LOUD_OFFSET) / 10) : 0;
        out[base + K] = pot > 1e-12 ? Math.max(0, Math.min(1, 1 - harm / pot)) : 0;
    }
    return { nf: nf, v: out };
}

function analizzaArmonici(slot) {
    var c = camp[slot];
    var r = armoniciDi(slot, c);
    if (!r) {
        outlet(1, "nome", slot, (c.etichetta || slot) + " · analisi non riuscita");
        post("otto_armonici: " + slot + " troppo corto per l'analisi o analisi FluCoMa mancante\n");
        return;
    }
    var hb = new Buffer("oa_" + slot + "_harm");
    hb.send("sizeinsamps", r.nf * (K + 1));
    hb.poke(1, 0, r.v);
    c.nf = r.nf;
    outlet(0, "nf" + slot, r.nf);
    outlet(0, "harmok" + slot, 1);
    var rum = 0;
    for (var f = 0; f < r.nf; f++) rum += r.v[f * (K + 1) + K];
    annota("armonici_" + slot, r.nf + " finestre, rumore medio " + (rum / r.nf).toFixed(2));
    post("otto_armonici: armonici di " + slot + ": " + r.nf + " finestre, rumore medio " + (rum / r.nf).toFixed(2) + "\n");
    if (c.etichetta) outlet(1, "nome", slot, c.etichetta);
    mappa();
}
