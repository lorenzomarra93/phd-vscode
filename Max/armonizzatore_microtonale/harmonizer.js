// harmonizer.js - cervello dell'armonizzatore microtonale (Max 9, oggetto [v8])
// Inlet 0: comandi dall'interfaccia e dati di fzero~ (pitch, amp).
// Outlet 0: messaggi per [poly~ harmo_voice 8] (target n, ratio r, gain g, win ms).
// Outlet 1: aggiornamenti dell'interfaccia.
//
// Scala: formato Scala .scl (https://www.huygens-fokker.org/scala/scl_format.html).
// Grado 0 = 1/1, gradi 1..N dal file; l'ultimo valore è il periodo (di solito 2/1).
//
// Modo 0, "intervallo fisso": la voce k suona sempre l'intervallo del grado step_k dalla 1/1
//   (rapporto R(step_k)); non serve riconoscere la nota.
// Modo 1, "segue la scala": fzero~ riconosce la nota del flauto, la si aggancia al grado d più
//   vicino della scala (costruita sulla tonica in Hz) e la voce k suona d + step_k gradi:
//   rapporto R(d + step_k) / R(d). L'armonia segue intonazione e vibrato del flauto.

autowatch = 1;
inlets = 1;
outlets = 2;

const NV = 8;
let scale = { name: "12-EDO", ratios: [] };    // ratios[0..N-1] = gradi 1..N (l'ultimo è il periodo)
let voiceOn = new Array(NV).fill(0);
let steps = [1, 2, 3, 4, 5, 6, 7, 8];
let mode = 0;
let tonic = 261.6256;                           // Hz della 1/1 (do centrale)
let win = 50;                                   // finestra del pitch shifter, ms
let gate = 0.01;                                // ampiezza minima per accettare una nota
let lastAmp = 0;
let degree = null, pendingDeg = null, pendingCount = 0;
let sentRatio = new Array(NV).fill(-1);

// ------------------------------------------------------------------ scala
function edo(n) {
    n = Math.max(1, Math.round(n));
    scale = { name: n + "-EDO", ratios: [] };
    for (let k = 1; k <= n; k++) scale.ratios.push(Math.pow(2, k / n));
    scaleChanged();
}

function parsePitch(tok) {
    if (tok === undefined) return null;
    tok = String(tok).trim();
    if (/^-?\d+\.\d*$|^-?\d*\.\d+$/.test(tok)) return Math.pow(2, parseFloat(tok) / 1200);   // cents
    let m = tok.match(/^(\d+)\/(\d+)$/);
    if (m) return parseInt(m[1]) / parseInt(m[2]);
    if (/^\d+$/.test(tok)) return parseInt(tok);                                               // rapporto intero
    return null;
}

function parseScl(text) {
    const lines = String(text).split(/\r\n|\r|\n/);
    const real = lines.filter(l => !/^\s*!/.test(l));            // via i commenti
    if (lines.length > 2 && real.length >= 2) {
        const desc = real[0].trim();
        const n = parseInt(real[1]);
        const vals = [];
        for (let i = 2; i < real.length && vals.length < n; i++) {
            const tok = real[i].trim().split(/\s+/)[0];
            if (tok === "") continue;
            const r = parsePitch(tok);
            if (r === null || r <= 0) throw new Error("valore non valido alla riga: " + real[i]);
            vals.push(r);
        }
        if (n > 0 && vals.length === n) return { name: desc || "scala senza nome", ratios: vals };
    }
    // ripiego: gli a capo si sono persi; cerco un intero N seguito da N valori di altezza
    const toks = String(text).split(/\s+/).filter(t => t.length);
    for (let i = 0; i < toks.length; i++) {
        if (!/^\d+$/.test(toks[i])) continue;
        const n = parseInt(toks[i]);
        if (n < 1 || i + n >= toks.length + 0) continue;
        const vals = [];
        for (let j = 1; j <= n; j++) {
            const r = parsePitch(toks[i + j]);
            if (r === null || r <= 0) break;
            vals.push(r);
        }
        if (vals.length === n) return { name: toks.slice(0, i).filter(t => t[0] !== "!").join(" ") || "scala", ratios: vals };
    }
    throw new Error("testo .scl non riconosciuto");
}

function loadScale(text, source) {
    try {
        scale = parseScl(text);
        scaleChanged();
        post("armonizzatore: scala caricata da " + source + ": " + scale.name + "\n");
    } catch (e) {
        ui("scale", "ERRORE: " + e.message);
        post("armonizzatore: " + e.message + "\n");
    }
}

function scltext(s) { loadScale(arrayfromargs(arguments).join(" "), "testo incollato"); }

function readscl(path) {
    path = arrayfromargs(arguments).join(" ");
    const f = new File(path, "read");
    if (!f.isopen) { ui("scale", "ERRORE: non riesco ad aprire " + path); return; }
    const lines = [];
    while (f.position < f.eof) lines.push(f.readline(4096));
    f.close();
    loadScale(lines.join("\n"), path.split("/").pop());
}

// rapporto del grado n (anche negativo o oltre il periodo)
function R(n) {
    const N = scale.ratios.length, period = scale.ratios[N - 1];
    const oct = Math.floor(n / N), d = n - oct * N;
    return Math.pow(period, oct) * (d === 0 ? 1 : scale.ratios[d - 1]);
}
const cents = r => 1200 * Math.log(r) / Math.LN2;

function scaleChanged() {
    const N = scale.ratios.length;
    ui("scale", "scala: " + scale.name + "  (" + N + " gradi, periodo " + cents(scale.ratios[N - 1]).toFixed(1) + " c)");
    const list = [0].concat(scale.ratios.map(cents)).map(c => c.toFixed(1));
    ui("cents", "gradi (cents): " + list.join("  "));
    degree = null;
    update(true);
}

// ------------------------------------------------------------------ interfaccia
function voice(k, v) { if (k >= 1 && k <= NV) { voiceOn[k - 1] = v ? 1 : 0; update(true); } }
function step(k, n) { if (k >= 1 && k <= NV) { steps[k - 1] = Math.round(n); update(true); } }
function setmode(m) { mode = m ? 1 : 0; degree = null; update(true); }
function settonic(hz) { if (hz > 0) { tonic = hz; degree = null; update(true); } }
function setgate(g) { gate = Math.max(0, g); }
function setwin(ms) {
    win = Math.max(10, Math.min(200, ms));
    outlet(0, "target", 0); outlet(0, "win", win);
    for (let k = 0; k < NV; k++) sentRatio[k] = -1;
    update(true);
}

function ui() { outlet(1, arrayfromargs(arguments)); }

// ------------------------------------------------------------------ riconoscimento della nota (modo 1)
function amp(a) { lastAmp = a; }

function pitch(hz) {
    if (mode !== 1) return;
    if (!(hz > 20) || lastAmp < gate) return;            // silenzio o rumore: tengo l'ultimo grado
    const N = scale.ratios.length;
    const c = cents(hz / tonic);
    // grado più vicino: cerco fra le ottave vicine
    let best = null, bestDist = 1e9;
    const per = cents(scale.ratios[N - 1]);
    const o0 = Math.floor(c / per);
    for (let o = o0 - 1; o <= o0 + 1; o++) {
        for (let d = 0; d < N; d++) {
            const dc = Math.abs(c - cents(R(o * N + d)));
            if (dc < bestDist) { bestDist = dc; best = o * N + d; }
        }
    }
    // isteresi: cambio grado solo se il nuovo si conferma per 3 analisi consecutive
    if (best !== degree) {
        if (best === pendingDeg) pendingCount++; else { pendingDeg = best; pendingCount = 1; }
        if (pendingCount >= 3 || degree === null) { degree = best; pendingCount = 0; update(false); }
    }
    const off = c - cents(R(degree === null ? best : degree));
    ui("pitch", "flauto: " + hz.toFixed(1) + " Hz  ·  grado " + degree + "  (" + (off >= 0 ? "+" : "") + off.toFixed(0) + " c)");
}

// ------------------------------------------------------------------ calcolo e invio dei rapporti
function update(labels) {
    for (let k = 0; k < NV; k++) {
        let r;
        if (mode === 0) r = R(steps[k]);
        else r = degree === null ? R(steps[k]) : R(degree + steps[k]) / R(degree);
        if (Math.abs(r - sentRatio[k]) > 1e-6) {
            outlet(0, "target", k + 1);
            outlet(0, "ratio", r);
            sentRatio[k] = r;
        }
        outlet(0, "target", k + 1);
        outlet(0, "gain", voiceOn[k]);
        ui("lab" + (k + 1), (steps[k] >= 0 ? "+" : "") + steps[k] + " gradi = " + cents(r).toFixed(1) + " c");
    }
}

function loadbang() {
    edo(12);
    setwin(win);
    for (let k = 0; k < NV; k++) ui("step" + (k + 1), steps[k]);
    ui("tonic", tonic); ui("win", win); ui("gate", gate);
    ui("pitch", "flauto: (attiva 'segue la scala' per vedere la nota)");
}
