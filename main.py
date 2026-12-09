"""Playbook 72 jam modal nol: dua sprint perbaikan toko online.

Program kecil ini merangkai satu teks playbook dari potongan-potongan
pendek, lalu menulisnya ke entry.txt. Tidak ada jaringan, tidak ada
pustaka luar: hanya pustaka standar Python.
"""

import os

# Angka-angka rencana, dipakai ulang supaya jumlahnya selalu konsisten.
SPRINT_PRICE = 250      # harga satu sprint perbaikan toko
SPRINT_COUNT = 2        # dua sprint = target tercapai
TARGET_TOTAL = 500      # target dolar pertama
WINDOW_HOURS = 72       # batas waktu, jam
START_CAPITAL = 0       # modal awal, dolar


def _title():
    """Satu baris pembuka: janji, harga, dan cara bayar."""
    head = "$0 to $500 in 72 hours: "
    tail = "two $250 store fixes, paid on delivery."
    return head + tail


def _numbered(number, window, body):
    """Satu langkah bernomor dengan jendela waktunya."""
    return str(number) + ". " + window + " " + body


def build_playbook():
    """Rangkai seluruh playbook dari fragmen-fragmen pendek."""
    lines = [_title(), ""]
    lines.append(_numbered(
        1,
        "H0-6, Upwork:",
        "pitch 8 'Shopify checkout fix' jobs from small store owners "
        "whose checkout errors. Say: 'I fix broken Shopify checkouts "
        "in 24h for $250, paid only when it works. Saw [error] on it. "
        "May I fix it?'",
    ))
    lines.append(_numbered(
        2,
        "H6-12, Gmail + contact forms:",
        "email 20 WooCommerce stores with slow pages or failed checkout. "
        "Say: 'Your checkout loses sales. I fix it in 24h "
        "for $250, paid only when it works.'",
    ))
    lines.append(_numbered(
        3,
        "H12-24, Upwork milestone:",
        "buyer 1 funds $250; feed the error to your AI assistant, apply "
        "its fix, test-order it, send a recording. Say: 'Fixed and "
        "tested. Please release the milestone.'",
    ))
    lines.append(_numbered(
        4,
        "H24-48, Upwork milestone:",
        "buyer 2, second owner, same pain, funds $250; same AI fix, "
        "test order, recording. Say: 'Same deal: $250, fixed in 24h, "
        "paid only when it works.'",
    ))
    lines.append(_numbered(
        5,
        "H48-72, handover:",
        "send each buyer a fix summary, ask for a 5-star review. Say: "
        "'All fixed. Please release it and leave a review.'",
    ))
    total = "$" + str(SPRINT_PRICE) + " + $" + str(SPRINT_PRICE)
    total += " = $" + str(TARGET_TOTAL) + " in " + str(WINDOW_HOURS)
    total += " hours, $" + str(START_CAPITAL) + " spent."
    lines.append(total)
    return "\n".join(lines)


def main():
    """Tulis playbook ke entry.txt di direktori output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = build_playbook()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
