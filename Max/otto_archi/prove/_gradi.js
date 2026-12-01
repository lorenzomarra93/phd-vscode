var OUT=[];function outlet(){};function post(){};function arrayfromargs(a){return Array.prototype.slice.call(a);}var T="! C:\\Audio\\Tunings\\MTS Packs\\World Scales Pack\\scl\\Ancient Greek Archytas Enharmonic.scl\n!\nArchytas' Enharmonic\n 7\n!\n 28/27\n 16/15\n 4/3\n 3/2\n 14/9\n 8/5\n 2/1\n";function File(){this.isopen=true;this.l=T.split('\n');this.i=0;this.position=0;this.eof=this.l.length;}File.prototype.readline=function(){this.position++;return this.l[this.i++];};File.prototype.close=function(){};// otto_archi.js - scala, gradi degli 8 oscillatori, registro dei parametri e registrazione
// Max 9, oggetto [js otto_archi.js] (sintassi ES5, va anche in [v8]).
//
// Ingresso: messaggi dall'interfaccia.
//   readscl <percorso>   carica un file Scala .scl
//   edo <n>              scala a n parti uguali dell'ottava (predefinita: 24)
//   ambito <ottave>      quanto si aprono gli 8 oscillatori con lo Slop al massimo
//   nuovocaso            nuovo seme per il gen~ (fasi, vibrato, scarti di timbro e di attacco)
//   param <nome> <val>   valore di un controllo (per il registro dei parametri)
//   registra 1 | 0       apre i file e registra / ferma
// Uscite: 0 -> gen~ (deg1..deg8 in cent, seed); 1 -> interfaccia (scala, gradi);
//         2 -> sfrecord~ 8 (voci); 3 -> sfrecord~ 2 (mix stereo).
//
// Gradi: le 8 voci si dispongono su altezze equidistanti (in cent) dentro l'ambito, centrate
// sulla fondamentale; ogni altezza va al grado libero piu' vicino della scala, ripetuta su piu'
// periodi. Con ambito 0 le voci formano un grappolo di gradi vicini attorno alla fondamentale.

autowatch = 1;
inlets = 1;
outlets = 4;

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
        post("otto_archi: " + e.message + "\n");
        return;
    }
    aggiorna();
    annota("scala", scale.name + " (" + path.split("/").pop() + ")");
    post("otto_archi: scala " + scale.name + ", " + scale.ratios.length + " gradi\n");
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
    annota("seed", seedN);
}

// ------------------------------------------------------------------ registro dei parametri
function param(nome, v) {
    params[nome] = v;
    annota(nome, v);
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
        if (!dir) { post("otto_archi: salva la patch prima di registrare\n"); return; }
        var d = new Date();
        var base = "otto_archi_" + d.getFullYear() + "-" + due(d.getMonth() + 1) + "-" + due(d.getDate()) +
            "_" + due(d.getHours()) + due(d.getMinutes()) + due(d.getSeconds());
        var f = new File(dir + base + "_parametri.csv", "write", "TEXT");
        if (!f.isopen) { post("otto_archi: non riesco a scrivere in " + dir + "\n"); return; }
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
        post("otto_archi: registro in " + reg.base + "_voci.wav (8 canali) e _mix.wav\n");
    } else if (!on && reg) {
        outlet(2, 0);
        outlet(3, 0);
        annota("fine", 1);
        reg.file.close();
        post("otto_archi: registrazione chiusa, parametri in " + reg.base + "_parametri.csv\n");
        reg = null;
    }
}

function loadbang() {
    edo(24);
}

loadbang();readscl("x");ambito(2.0);JSON.stringify([scale.name, gradi]);