"""Prototipi di R1 (5 nov 2026). Solo angolo e altezza: R2 e R3 restano quelle del paper.
Ogni funzione riceve le voci in ordine di partitura (vl I, vl II, vla, vc) e restituisce
theta (radianti, 0 = destra, 90 gradi = davanti) e z prima di R2/R3."""
import numpy as np
W = {0: 0., 1: 1., 2: .7, 3: .2, 4: .15, 5: .05, 6: .85}      # pesi del paper
def ic(a, b):
    s = abs(a-b) % 12
    return min(s, 12-s)
def voice_tension(p):
    """d_i: media dei pesi fra la voce i e le altre. La media dei d_i e' t."""
    n = len(p)
    if n < 2: return np.zeros(n)
    return np.array([sum(W[ic(p[i], p[j])] for j in range(n) if j != i)/(n-1) for i in range(n)])
def tension(p): return float(voice_tension(p).mean())
def rank_z(p):
    p = np.array(p, float); return .3*(p-p.mean())/12

def r1_paper(p, phase=None):
    """R1 attuale. phase = indice fisso per strumento (alfabetico: vc 0, vla 1, vl I 2, vl II 3)."""
    t = tension(p); pc = np.array(p) % 12
    th = (1-t)*np.pi*pc/11 + t*2*np.pi*pc/12
    k = np.array(phase if phase is not None else range(len(p)))
    return th, t*np.sin(2*th+.7*k)+rank_z(p)

def _centre(th):
    return np.arctan2(np.sin(th).sum(), np.cos(th).sum())
def r1_chrom_centred(p, **_):
    """Cerchio cromatico, ogni accordo ruotato col baricentro davanti."""
    th = 2*np.pi*(np.array(p) % 12)/12
    return th-_centre(th)+np.pi/2, rank_z(p)
def r1_fifths_centred(p, **_):
    """Cerchio delle quinte, ogni accordo ruotato col baricentro davanti."""
    th = 2*np.pi*((7*np.array(p)) % 12)/12
    if np.hypot(np.sin(th).sum(), np.cos(th).sum()) < 1e-9: return th+np.pi/2, rank_z(p)
    return th-_centre(th)+np.pi/2, rank_z(p)
def seats(n, half=np.radians(30)):
    """Posti in partitura: prima voce a sinistra, ultima a destra, fra -half e +half."""
    return np.linspace(-half, half, n) if n > 1 else np.zeros(1)
def r1_fan(p, half=np.radians(30), **_):
    """Ventaglio: posto fisso + spinta verso il retro pari alla tensione della voce.
    psi_i = |a_i| + pi*d_i sul lato della voce; z = (d_i - t) + ottava."""
    d = voice_tension(p); a = seats(len(p), half)
    side = np.sign(a); side[side == 0] = 1
    psi = np.abs(a)+np.pi*d
    return np.pi/2-(-side)*psi*(-1), (d-d.mean())+rank_z(p)

def push_lin(d): return np.pi*d
def push_s(d):   return np.pi*np.sin(np.pi*d/2)**2      # 0 -> 0, 0.5 -> 90 gradi, 1 -> 180 gradi
def fan(p, push=push_s, half=np.radians(30), seat=None, n_seats=None):
    """Ventaglio generico. seat = indice di posto di ogni voce sonante (default: in ordine)."""
    n = n_seats or len(p); a_all = seats(n, half)
    a = a_all if seat is None else a_all[np.array(seat)]
    d = voice_tension(p); side = np.where(a < 0, -1., 1.)
    psi = np.abs(a)+push(d)
    return np.pi/2-side*psi, (d-d.mean())+rank_z(p)
