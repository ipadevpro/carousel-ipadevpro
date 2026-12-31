"""Efek suara CC0 dari template/sfx.  Di musik.py: from musik8 import *; from sfx import *; efek('petir', 14.17, .9)
efek(nama, detik, volume, nada=1, potong=None, ulang=1, jeda=.2, bit=True)  nada 2 = satu oktaf naik; bit = dibuat renyah ala 8-bit"""
import os, subprocess
from functools import lru_cache
import numpy as np
from musik8 import SR, add, fx
_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../sfx')
@lru_cache(None)
def _muat(n):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{_D}/{n}.ogg', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).astype(float); i = np.argmax(abs(a) > .05 * abs(a).max()); return a[i:] / (np.sort(abs(a))[-max(1, len(a) // 400)] + 1e-9)
def efek(nama, t, v=.5, nada=1., potong=None, ulang=1, jeda=.2, bit=True):
    a = _muat(nama)
    if nada != 1: a = np.interp(np.arange(0, len(a) - 1, nada), np.arange(len(a)), a)
    if potong: a = np.tile(a, int(np.ceil(potong * SR / len(a))))[:int(potong * SR)].copy(); k = min(len(a) // 4, int(.08 * SR)); a[:k // 4] *= np.linspace(0, 1, k // 4); a[-k:] *= np.linspace(1, 0, k)
    a = a.clip(-1, 1)
    if bit: a = .55 * a + .45 * np.round(np.repeat(a[::4], 4)[:len(a)] * 14) / 14
    for i in range(ulang): add(fx, max(0, t + i * jeda - .015), a * v)      # suara 15 ms lebih dulu dari gambar
