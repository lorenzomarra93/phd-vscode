// flauto_spazio.js (v8): regole spaziali dal vivo per il flauto.
// Attacco veloce -> davanti, suono sostenuto -> dietro; acuto -> in alto, grave -> in basso.
// Ingressi: "att <dB>" (differenza fra inviluppo veloce e lento, fluid.ampfeature~),
//           "pitch <midi> <confidenza>" (fluid.pitch~), "loud <dB> <picco>" (fluid.loudness~),
//           "clic" (test di latenza), parametri "<nome> <valore>".
// Uscite: 0 = indice azimut elevazione distanza (verso /icst/ambi/sourceindex/aed), 1 = valori per lo schermo.
autowatch = 1;
inlets = 1;
outlets = 2;

var P = {
    thlo: 3,        // dB: sotto questa differenza non è un attacco
    thhi: 12,       // dB: da qui l'attacco è pieno (tutto davanti)
    release: 600,   // ms: tempo di ritorno verso il fondo dopo un attacco
    width: 0.5,     // -1..1: 0 = linea dritta attraverso il centro, 1 = arco a destra, -1 = arco a sinistra
    notelo: 60,     // MIDI: nota più grave (in basso)
    notehi: 96,     // MIDI: nota più acuta (in alto)
    ello: -20,      // gradi: elevazione della nota grave
    elhi: 60,       // gradi: elevazione della nota acuta
    conf: 0.6,      // confidenza minima dell'altezza
    glide: 80,      // ms: levigatura dell'elevazione
    gate: -50,      // dB: sotto questa soglia è silenzio, la sorgente resta ferma
    index: 1,       // sorgente dell'AmbiEncoder (da 1)
    dist: 1,        // distanza (raggio)
    dmin: 0.25      // distanza minima quando il percorso passa dal centro
};

var attMax = 0, a = 0, elT = null, el = 0, lev = -100;
var clicT = null, last = null, lastSend = 0, tPrev = Date.now();

function clip(v, lo, hi) { return v < lo ? lo : (v > hi ? hi : v); }

function anything() {
    var v = arrayfromargs(arguments);
    if (P.hasOwnProperty(messagename) && v.length > 0) P[messagename] = v[0];
}

function att(v) { if (v > attMax) attMax = v; }

function pitch(f, c) {
    if (c >= P.conf && lev > P.gate && f > 0) {
        var t = clip((f - P.notelo) / (P.notehi - P.notelo), 0, 1);
        elT = P.ello + t * (P.elhi - P.ello);
    }
    outlet(1, "pitch", f, c);
}

function loud(l) { lev = l; outlet(1, "loud", l); }

function clic() { clicT = Date.now(); }

function tick() {
    var now = Date.now();
    var dt = Math.max(1, now - tPrev);
    tPrev = now;

    // quanto è "attacco" il suono adesso (0..1)
    var raw = clip((attMax - P.thlo) / (P.thhi - P.thlo), 0, 1);
    attMax = 0;
    var jump = false;
    if (lev > P.gate || raw > 0) {
        var held = a * Math.exp(-dt / Math.max(1, P.release));
        if (raw > held) { jump = raw - a > 0.2; a = raw; } else a = held;
        if (elT !== null) el += (elT - el) * (1 - Math.exp(-dt / Math.max(1, P.glide)));
    }

    if (clicT !== null) {
        if (raw > 0.5) { outlet(1, "latenza", now - clicT); clicT = null; }
        else if (now - clicT > 1000) { outlet(1, "latenza", -1); clicT = null; }
    }

    // davanti (a = 1) -> dietro (a = 0) su mezza ellisse; +X destra, +Y davanti
    var th = Math.PI * (1 - a);
    var x = P.width * Math.sin(th), y = Math.cos(th);
    var rh = Math.max(Math.sqrt(x * x + y * y), P.dmin);
    var az = Math.atan2(x, y) * 180 / Math.PI;
    var d = rh * P.dist;

    var changed = last === null || Math.abs(az - last[0]) > 0.2 || Math.abs(el - last[1]) > 0.2 || Math.abs(d - last[2]) > 0.005;
    if ((changed && now - lastSend >= 15) || jump || now - lastSend >= 500) {
        outlet(0, P.index, az, el, d);
        last = [az, el, d];
        lastSend = now;
    }
    outlet(1, "a", a);
    outlet(1, "az", az);
    outlet(1, "el", el);
    outlet(1, "d", d);
}

var task = new Task(tick, this);
task.interval = 10;
task.repeat();

function notifydeleted() { task.cancel(); }
