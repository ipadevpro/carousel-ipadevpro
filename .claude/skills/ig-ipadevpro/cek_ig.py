"""Pengecek hook dan caption Instagram Bahasa Indonesia untuk @ipadevpro. Tanpa jaringan."""
import argparse, re, sys

AJAKAN = {
    "komentar": r"\bkomentar(?:kan)?\s+[\"“]?RPP\b", "DM": r"\bDM saya\b",
    "simpan": r"(?:^|[.!?\n]\s*)simpan\b", "kirim": r"(?:^|[.!?\n,]\s*|\blalu )kirim(?:kan)?\b",
    "follow": r"\bfollow @?\w+",
}

def cek(hook, caption, platform="ig"):
    h = []
    add = lambda s, n, d: h.append((s, n, d))
    if hook:
        n = len(hook.split())
        add("OK" if n <= 12 else "GAGAL", "HOOK", f"{n} kata (maks 12)")
        pola = "?" in hook and re.search(r"\bjangan\b", hook, re.I)
        add("OK" if pola else "PERIKSA", "POLA", "tanya + Jangan" if pola else "bukan pola tanya + Jangan (wajar untuk jalur B/C)")
    if caption:
        c = caption.strip()
        awal = c.split("\n")[0]
        add("OK" if len(c) <= 2200 else "GAGAL", "PANJANG", f"{len(c)} karakter (batas 2200)")
        add("OK" if len(c) <= 1200 else "PERIKSA", "RINGKAS", "target 1200 karakter atau kurang")
        add("OK" if len(awal) <= 125 else "GAGAL", "BARIS PERTAMA", f"{len(awal)} karakter (terlihat 125)")
        tag = re.findall(r"#\w+", c)
        add("OK" if len(tag) <= 5 else "GAGAL", "HASHTAG", f"{len(tag)} (batas 5)")
        a = [k for k, p in AJAKAN.items() if re.search(p, c, re.I | re.M)]
        add("OK" if len(a) <= 2 else "GAGAL", "AJAKAN", f"{', '.join(a) or 'tidak ada'} (maks 1 utama + 1 pendamping)")
        if platform == "ig":
            add("GAGAL" if re.search(r"https?://", c) else "OK", "LINK", "link tidak bisa diklik di caption IG")
        add("GAGAL" if "—" in c else "OK", "TANDA PISAH", "tanpa em dash")
    return h

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--hook", default=""); p.add_argument("--caption")
    p.add_argument("--platform", choices=("ig", "fb"), default="ig")
    a = p.parse_args()
    if not a.hook and not a.caption: p.error("isi --hook atau --caption")
    hasil = cek(a.hook, open(a.caption, encoding="utf-8").read() if a.caption else "", a.platform)
    for s, n, d in hasil: print(f"{s:8} {n:14} {d}")
    sys.exit(any(s == "GAGAL" for s, _, _ in hasil))
