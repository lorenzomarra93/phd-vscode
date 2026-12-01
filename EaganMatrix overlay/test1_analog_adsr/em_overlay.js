// em_overlay.js - motore del test 1 (preset di sistema "Analog ADSR")
// Protocollo: HakenMidi.h 10.80 e EaganMatrix Overlay Developer's Guide (fw 10.77+).
// Inlet 0: byte MIDI da [midiin] (int) e comandi dall'interfaccia.
// Outlet 0: messaggi MIDI per [midiout] (liste di byte).
// Outlet 1: aggiornamenti dell'interfaccia (status, preset, fw, labN, dialN, ...).

autowatch = 1;
inlets = 1;
outlets = 2;

const EXPECTED_PRESET = "Analog ADSR";
const MAX14 = 0x3f80;        // 1.0 per le macro unipolari i..vi (HakenMidi.h: max14)
const WAVES = ["dente di sega", "quadra", "triangolo"];
const ROMAN = ["i", "ii", "iii", "iv", "v", "vi"];
const HW = {1: "Continuum full LA", 2: "Continuum half LA", 3: "Continuum full", 4: "Continuum half",
            5: "ContinuuMini", 6: "Osmose", 7: "Slim 21", 8: "Slim 46", 9: "Slim 70",
            10: "EaganMatrix Module", 11: "EaganMatrix Micro"};
const STREAMS = {0: "Name", 1: "ConText", 16: "MacroHi", 17: "MacroLo", 19: "Form_Poke", 20: "Mat_Poke"};
const TASKS = {4: "downloadOkData", 5: "archiveOk", 9: "reduceGain", 10: "reducePoly",
               12: "eraseMessage", 16: "configToMidi", 23: "tenSecsOld", 79: "loadsToMidi"};

// ---------------------------------------------------------------- log su file
let logPath = null;
let logQueue = [];
let t0 = Date.now();
let verbose = 0;               // 1 = registra anche X/Y/Z delle dita
const flusher = new Task(flushLog, this);

const jsthis = this;

// il log va in overlay_log.txt, accanto alla patch (la patch deve essere salvata)
function initLog() {
    if (logPath) return true;
    const fp = jsthis.patcher.filepath;          // "Disco:/percorso/patch.maxpat"
    if (!fp) return false;
    logPath = fp.substring(0, fp.lastIndexOf("/") + 1) + "overlay_log.txt";
    const f = new File(logPath, "write", "TEXT");
    if (f.isopen) {
        f.writeline("# log overlay test 1 - " + new Date().toString());
        f.close();
    }
    flusher.interval = 300;
    flusher.repeat();
    return true;
}

function loadbang() {
    initLog();
    ui("status", "scegli le porte MIDI, poi premi connetti");
}

function log(line) {
    initLog();
    const s = ((Date.now() - t0) / 1000).toFixed(3);
    logQueue.push(s + "  " + line);
}

function flushLog() {
    if (!logPath || logQueue.length === 0) return;
    const f = new File(logPath, "readwrite", "TEXT");
    if (!f.isopen) return;
    f.position = f.eof;
    for (const l of logQueue) f.writeline(l);
    f.close();
    logQueue = [];
}

function verbosity(v) { verbose = v ? 1 : 0; log("verbose = " + verbose); }

function ui() { outlet(1, arrayfromargs(arguments)); }

// ---------------------------------------------------------------- uscita MIDI
function send(bytes, note) {
    outlet(0, bytes);
    log("-> " + describe(bytes) + (note ? "   " + note : ""));
}

function cc(ch, num, val) { send([0xB0 + ch - 1, num, val & 127]); }

function connect() {
    t0 = Date.now();
    log("connessione: matRefresh, configToMidi, loadsToMidi");
    send([0xBF, 45, 124], "matRefresh (uscita MIDI completa)");
    send([0xBF, 109, 16], "configToMidi (configurazione corrente)");
    send([0xBF, 109, 79], "loadsToMidi (anche i preset caricati dopo)");
    ui("status", "richiesta inviata, attendo risposta...");
}

function refresh() { send([0xBF, 109, 16], "configToMidi"); }

function panic() {
    for (let ch = 1; ch <= 16; ch++) outlet(0, [0xB0 + ch - 1, 120, 0]);
    log("-> All Sound Off su 16 canali");
}

// macro i..vi a 14 bit: cc86 (7 bit bassi) poi cc12..17 (7 bit alti), canale 1
function macro(n, v14) {
    if (n < 1 || n > 6) return;
    v14 = Math.max(0, Math.min(MAX14, Math.round(v14)));
    outlet(0, [0xB0, 86, v14 & 127]);
    outlet(0, [0xB0, 11 + n, v14 >> 7]);
    log("-> macro " + ROMAN[n - 1] + " = " + (v14 / MAX14).toFixed(4) + "  (cc86 " + (v14 & 127) + ", cc" + (11 + n) + " " + (v14 >> 7) + ")");
}

// forma d'onda del WaveBank: poke di matrice (stream 20), id 99 banco A, 98 banco B
function wave(bank, idx) {
    if (idx < 0 || idx > 2) return;
    const id = bank === "A" ? 99 : 98;
    outlet(0, [0xBF, 56, 20]);
    outlet(0, [0xAF, id, idx]);
    log("-> WaveBank " + bank + " = " + WAVES[idx] + "  (cc56 20, poke " + id + " " + idx + ")");
}
function waveA(i) { wave("A", i); }
function waveB(i) { wave("B", i); }

function portout(name) { log("porta MIDI out: " + name); }
function portin(name) { log("porta MIDI in: " + name); }

// ---------------------------------------------------------------- ingresso MIDI
let status = 0, need = 0, data = [];
let stream = -1, streamBytes = [];
let frac = 0, versHi = null, fw = null, presetName = "", conText = "";

function msg_int(b) {
    if (b >= 0xF8) return;                         // real time
    if (b >= 0x80) {
        if (b >= 0xF0) { status = 0; return; }     // sysex e comuni: ignorati
        status = b; data = [];
        const t = b & 0xF0;
        need = (t === 0xC0 || t === 0xD0) ? 1 : 2;
        return;
    }
    if (!status) return;
    data.push(b);
    if (data.length === need) {
        handle(status, data);
        data = [];                                 // running status
    }
}

function handle(st, d) {
    const t = st & 0xF0, ch = (st & 0x0F) + 1;
    if (ch === 16 && t === 0xB0) return ch16cc(d[0], d[1]);
    if (ch === 16 && t === 0xA0) return sdata(d[0], d[1]);
    if (ch === 1 && t === 0xB0) return ch1cc(d[0], d[1]);
    if (t === 0x90 || t === 0x80) {
        log("<- ch" + ch + (t === 0x90 ? " nota on " : " nota off ") + d[0]);
        return;
    }
    if (verbose) log("<- " + describe([st].concat(d)));
}

function ch1cc(num, val) {
    if (num === 86) { frac = val; return; }
    if (num >= 12 && num <= 17) {
        const n = num - 11, v14 = (val << 7) | frac;
        frac = 0;
        ui("dial" + n, v14);
        log("<- macro " + ROMAN[n - 1] + " = " + (v14 / MAX14).toFixed(4));
        return;
    }
    frac = 0;
    if (verbose) log("<- ch1 cc" + num + " " + val);
}

function ch16cc(num, val) {
    switch (num) {
    case 56:
        if (val === 127) endStream();
        else { stream = val; streamBytes = []; }
        return;
    case 102: versHi = val; return;
    case 103:
        if (versHi !== null) {
            fw = versHi * 128 + val;
            ui("fw", "firmware " + (fw / 100).toFixed(2));
            log("<- firmware " + (fw / 100).toFixed(2));
            if (fw !== 1080) ui("status", "attenzione: firmware " + (fw / 100).toFixed(2) + ", Editor 10.80");
        }
        return;
    case 104: {
        const hw = (val & 0x7c) >> 2;
        ui("hw", HW[hw] || ("hardware " + hw));
        log("<- hardware " + (HW[hw] || hw));
        return;
    }
    case 109:
        log("<- ccTask " + val + (TASKS[val] ? " " + TASKS[val] : ""));
        return;
    case 118:
        log("<- pong " + val);
        return;
    default:
        if (verbose) log("<- ch16 cc" + num + " " + val);
    }
}

function sdata(a, b) {
    if (stream < 0) return;
    streamBytes.push(a, b);
    if (stream === 20 || stream === 19) {          // poke: coppie id,valore
        if (stream === 20 && (a === 99 || a === 98) && b <= 2) {
            ui(a === 99 ? "waveA" : "waveB", b);
        }
    }
}

function endStream() {
    const name = STREAMS[stream] || ("stream " + stream);
    if (stream === 0 || stream === 1) {
        const txt = streamBytes.filter(x => x > 0).map(x => String.fromCharCode(x)).join("");
        if (stream === 0) gotName(txt); else gotConText(txt);
    } else {
        log("<- stream " + name + " (" + streamBytes.length + " byte)");
    }
    stream = -1; streamBytes = [];
}

function gotName(txt) {
    presetName = txt.trim();
    log("<- preset: " + presetName);
    ui("preset", presetName);
    if (presetName.indexOf(EXPECTED_PRESET) === 0) ui("status", "preset giusto: puoi suonare");
    else ui("status", "carica il preset di sistema \"" + EXPECTED_PRESET + "\"");
}

// testo di controllo: "i=Filter_0b ii=Res_0b ... C=categorie A=autore"
function gotConText(txt) {
    conText = txt;
    if (!presetName) ui("status", "connesso: testo di controllo ricevuto");
    log("<- testo di controllo: " + txt.replace(/\n/g, " | "));
    for (let n = 1; n <= 6; n++) ui("lab" + n, ROMAN[n - 1]);
    const re = /(^|\s)(i|ii|iii|iv|v|vi)=([^\s]+)/g;
    let m;
    while ((m = re.exec(txt)) !== null) {
        const n = ROMAN.indexOf(m[2]) + 1;
        const label = m[3].split("_")[0].replace(/\./g, " ");
        ui("lab" + n, ROMAN[n - 1] + "  " + label);
    }
}

// ---------------------------------------------------------------- descrizione per il log
function describe(bytes) {
    const st = bytes[0], t = st & 0xF0, ch = (st & 0x0F) + 1;
    const names16 = {34: "FormSel", 45: "MatOp", 56: "Stream", 109: "Task", 116: "Ping", 0: "BankH", 32: "BankL"};
    if (t === 0xB0) {
        const nm = (ch === 16 && names16[bytes[1]]) ? " " + names16[bytes[1]] : "";
        return "ch" + ch + " cc" + bytes[1] + " " + bytes[2] + nm;
    }
    if (t === 0xA0) return "ch" + ch + " sData " + bytes[1] + " " + bytes[2];
    return bytes.join(" ");
}
