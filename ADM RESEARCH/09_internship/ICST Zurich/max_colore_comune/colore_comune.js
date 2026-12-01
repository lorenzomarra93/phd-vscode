// Colore in comune in tempo reale fra 4 suoni, uscita OSC. 26 novembre 2026.
// Va nell'oggetto [js colore_comune.js] di colore_comune_4.maxpat.
//
// Ingressi 1-4: liste di bande (da fluid.melbands~, ampiezze lineari), una lista per ingresso a ogni hop.
// Ingresso 1 accetta anche i messaggi di impostazione (vedi sotto).
// Uscita 1: messaggi OSC pronti per [udpsend]:  /colore/12 0.83 ... (6 coppie)  e  /spostamento/12 0.20 ...
// Uscita 2: lista di 6 valori del colore in comune (12 13 14 23 24 34) per la grafica.
//
// Stessi passi dell'analisi offline (pipeline/somiglianza.py, differenza_spettro.py):
//   energia per banda = ampiezza^2; bande oltre SOGLIA dB sotto la piu' forte del fotogramma = 0;
//   compressione energia^ESPONENTE (0,23, come la loudness); profilo normalizzato a somma 1;
//   colore in comune = somma dei minimi banda per banda (1 = stesso profilo, 0 = nessuna banda in comune);
//   spostamento = di quante bande va spostata in media l'energia (Wasserstein 1D), diviso SCALA (8 bande), max 1;
//   silenzio (energia totale sotto GATE dBFS): si tiene l'ultimo profilo valido;
//   lisciatura esponenziale con costante di tempo LISCIO secondi (offline: media mobile di 1 s).
// Differenza dall'offline: bande mel di FluCoMa invece delle 24 bande Bark.
//
// Messaggi (all'ingresso 1): liscio <s>, soglia <dB>, esponente <x>, gate <dBFS>, scala <bande>, indirizzo <prefisso>,
//                            reset, stampa

inlets = 4;
outlets = 2;

var N = 4;
var LISCIO = 1.0;
var SOGLIA_DB = -60.0;
var ESPONENTE = 0.23;
var GATE_DB = -70.0;
var SCALA = 8.0;
var PREFISSO = "/colore";
var PREFISSO_SP = "/spostamento";

var profili = [null, null, null, null];     // ultimo profilo valido di ciascun ingresso
var lisci = null;                           // valori lisciati, 6 colori + 6 spostamenti
var ultimo_t = 0;
var COPPIE = [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]];
var NOMI = ["12", "13", "14", "23", "24", "34"];

function profilo(bande) {
    // bande: ampiezze lineari. Restituisce il profilo normalizzato, oppure null nel silenzio.
    var n = bande.length, e = new Array(n), tot = 0, mx = 0, i;
    for (i = 0; i < n; i++) {
        var a = Math.abs(bande[i]);
        e[i] = a * a;
        tot += e[i];
        if (e[i] > mx) mx = e[i];
    }
    if (tot <= 0 || 10 * Math.log(tot) / Math.LN10 < GATE_DB) return null;
    var pav = mx * Math.pow(10, SOGLIA_DB / 10), somma = 0;
    var p = new Array(n);
    for (i = 0; i < n; i++) {
        p[i] = e[i] < pav ? 0 : Math.pow(e[i], ESPONENTE);
        somma += p[i];
    }
    if (somma <= 0) return null;
    for (i = 0; i < n; i++) p[i] /= somma;
    return p;
}

function in_comune(a, b) {
    var s = 0, n = Math.min(a.length, b.length);
    for (var i = 0; i < n; i++) s += Math.min(a[i], b[i]);
    return Math.min(1, s);
}

function spostamento(a, b) {
    var ca = 0, cb = 0, s = 0, n = Math.min(a.length, b.length);
    for (var i = 0; i < n; i++) { ca += a[i]; cb += b[i]; s += Math.abs(ca - cb); }
    return Math.min(1, s / SCALA);
}

function calcola(dt) {
    var grezzi = [], k;
    for (k = 0; k < COPPIE.length; k++) {
        var a = profili[COPPIE[k][0]], b = profili[COPPIE[k][1]];
        grezzi.push(a && b ? in_comune(a, b) : -1);
    }
    for (k = 0; k < COPPIE.length; k++) {
        var a2 = profili[COPPIE[k][0]], b2 = profili[COPPIE[k][1]];
        grezzi.push(a2 && b2 ? spostamento(a2, b2) : -1);
    }
    if (lisci === null) {
        lisci = grezzi.slice();
    } else {
        var u = LISCIO > 0 ? Math.min(1, dt / LISCIO) : 1;
        for (k = 0; k < grezzi.length; k++) {
            if (grezzi[k] < 0) continue;                       // coppia non misurabile: tiene il valore
            if (lisci[k] < 0) lisci[k] = grezzi[k];
            else lisci[k] += u * (grezzi[k] - lisci[k]);
        }
    }
    return lisci;
}

function list() {
    var bande = arrayfromargs(arguments);
    var p = profilo(bande);
    if (p) profili[inlet] = p;                                 // nel silenzio resta l'ultimo profilo
    if (inlet !== 0) return;                                    // si calcola al ritmo dell'ingresso 1
    var ora = new Date().getTime() / 1000;
    var dt = ultimo_t > 0 ? Math.min(0.5, Math.max(0.001, ora - ultimo_t)) : 0.02;
    ultimo_t = ora;
    var v = calcola(dt);
    var colori = [];
    for (var k = 0; k < COPPIE.length; k++) {
        if (v[k] >= 0) outlet(0, PREFISSO + "/" + NOMI[k], v[k]);
        if (v[k + 6] >= 0) outlet(0, PREFISSO_SP + "/" + NOMI[k], v[k + 6]);
        colori.push(v[k] >= 0 ? v[k] : 0);
    }
    outlet(1, colori);
}

function liscio(x) { LISCIO = Math.max(0, x); }
function soglia(x) { SOGLIA_DB = x; }
function esponente(x) { ESPONENTE = Math.max(0.01, x); }
function gate(x) { GATE_DB = x; }
function scala(x) { SCALA = Math.max(1, x); }
function indirizzo(s) { PREFISSO = String(s); }
function reset() { profili = [null, null, null, null]; lisci = null; ultimo_t = 0; }
function stampa() {
    post("colore_comune: liscio " + LISCIO + " s, soglia " + SOGLIA_DB + " dB, esponente " + ESPONENTE +
         ", gate " + GATE_DB + " dBFS, scala " + SCALA + " bande, indirizzo " + PREFISSO + "\n");
}
