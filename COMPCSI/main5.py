"""
Cerita Horor Interaktif (dengan fallback non-interaktif)

Fitur:
- Jika dijalankan di terminal interaktif, pengguna bisa memilih alur cerita lewat input().
- Jika dijalankan di lingkungan non-interaktif (sandbox yang memicu OSError saat input()),
  program akan menggunakan nilai default / acak sehingga tidak crash.
- Menyediakan fungsi `build_story_from_choices` yang dapat dipanggil secara programatik (berguna
  untuk testing).
- Menyertakan beberapa test otomatis yang dijalankan pada mode non-interaktif.

Cara pakai:
- Jalankan `python cerita_horor_choice.py`.
  - Jika terminal mendukung stdin (tty), ikuti pilihan interaktif.
  - Jika tidak, script otomatis menjalankan test dan menampilkan contoh cerita.
"""

import random
import sys
from typing import Dict, Optional


def build_story_from_choices(choices: Dict[str, str]) -> str:
    """Buat cerita berdasarkan pilihan yang disediakan dalam dict.
    keys yang didukung dalam choices: 'setting', 'protagonis', 'insiden', 'twist'
    Jika key tidak disediakan, akan dipilih secara acak dari daftar default.
    Fungsi ini tidak memanggil input() sehingga aman untuk unit test / environment non-interaktif.
    """
    SETTINGS = [
        "rumah tua di pinggir hutan, tempat suara aneh sering terdengar.",
        "sekolah tua yang lampunya berkedip dan koridornya panjang gelap.",
        "hotel tua di tepi kota yang selalu dingin walau siang hari.",
    ]

    PROTAGONISTS = [
        "siswa yang mencari jalan keluar.",
        "penjaga malam yang mulai curiga ada sesuatu yang mengikutinya.",
        "anak kos yang pulang larut malam setelah tugas kuliah.",
    ]

    INCIDENTS = [
        "Langkah itu semakin dekat setiap kali kamu berhenti.",
        "Bayangan di cermin tampak bergerak sendiri.",
        "Panggilan telepon menerima bisikan tanpa suara.",
    ]

    TWISTS = [
        "Pintu keluar mengarah kembali ke tempat kamu mulai.",
        "Ruangan itu penuh dengan foto dirimu yang sedang tidur.",
        "Semua jam berhenti pada pukul tiga pagi.",
    ]

    setting = choices.get('setting') or random.choice(SETTINGS)
    protagonis = choices.get('protagonis') or random.choice(PROTAGONISTS)
    insiden = choices.get('insiden') or random.choice(INCIDENTS)
    twist = choices.get('twist') or random.choice(TWISTS)

    ending_list = [
        "Tiba-tiba semua lampu padam, dan kamu merasakan napas di belakangmu...",
        "Kamu tersadar di tempat tidurmu—tapi pintu kamarmu kini terbuka sedikit.",
        "Suara itu berbisik: 'Giliranmu sekarang...'.",
    ]

    ending = random.choice(ending_list)

    story = (
        f"Di {setting}\n"
        f"Kamu, {protagonis}\n"
        f"{insiden}\n"
        f"{twist}\n"
        f"{ending}"
    )

    return story


# --- Helpers for safe interactive input ---

def safe_input(prompt: str, default: Optional[str] = None) -> Optional[str]:
    """Coba melakukan input(); jika gagal (OSError / EOFError) kembalikan default.
    Fungsi ini memastikan program tidak crash di lingkungan tanpa stdin.
    """
    try:
        return input(prompt)
    except (OSError, EOFError):
        # Non-interactive environment: kembalikan default
        return default


def mulai_cerita_interactive():
    """Jalankan mode interaktif (menggunakan safe_input).
    Mode ini hanya efektif bila environment mendukung stdin; jika tidak, safe_input akan
    mengembalikan default dan flow tetap berjalan tanpa crash.
    """
    print("=== CERITA HOROR INTERAKTIF ===")
    print("Kamu akan memilih sendiri arah cerita. Ketik angka sesuai pilihanmu.\n")

    print("1. Rumah tua di pinggir hutan")
    print("2. Sekolah tua setelah jam malam")
    tempat = safe_input("Pilih setting (1/2, default 1): ", default="1") or "1"

    if tempat.strip() == '1':
        setting = "rumah tua di pinggir hutan, tempat suara aneh sering terdengar."
    else:
        setting = "sekolah tua yang lampunya berkedip dan koridornya panjang gelap."

    print("\n1. Siswa yang tersesat")
    print("2. Penjaga malam baru")
    karakter = safe_input("Pilih peran (1/2, default 1): ", default="1") or "1"

    if karakter.strip() == '1':
        protagonis = "siswa yang mencari jalan keluar."
    else:
        protagonis = "penjaga malam yang mulai curiga ada sesuatu yang mengikutinya."

    print("\n1. Mendengar langkah kaki di belakang")
    print("2. Melihat bayangan di cermin")
    kejadian = safe_input("Pilih kejadian (1/2, default 1): ", default="1") or "1"

    if kejadian.strip() == '1':
        insiden = "Langkah itu semakin dekat setiap kali kamu berhenti."
    else:
        insiden = "Bayangan itu tersenyum meski kamu tidak."

    print("\n1. Kabur ke pintu keluar")
    print("2. Bersembunyi di ruangan terdekat")
    aksi = safe_input("Pilih tindakan (1/2, default 1): ", default="1") or "1"

    if aksi.strip() == '1':
        twist = "Pintu keluar mengarah kembali ke tempat kamu mulai."
    else:
        twist = "Ruangan itu penuh dengan foto dirimu yang sedang tidur."

    story = build_story_from_choices({
        'setting': setting,
        'protagonis': protagonis,
        'insiden': insiden,
        'twist': twist,
    })

    print("\n=== CERITA HOROR ===\n")
    print(story)
    print("\n=== SELESAI ===")


# --- Simple tests (dijalankan otomatis di non-interactive mode) ---

def _test_build_story_from_choices_full_match():
    choices = {
        'setting': 'rumah tua di pinggir hutan, tempat suara aneh sering terdengar.',
        'protagonis': 'siswa yang mencari jalan keluar.',
        'insiden': 'Langkah itu semakin dekat setiap kali kamu berhenti.',
        'twist': 'Pintu keluar mengarah kembali ke tempat kamu mulai.',
    }
    s = build_story_from_choices(choices)
    # Pastikan semua potongan yang dimasukkan muncul utuh (case-insensitive)
    assert choices['setting'].lower() in s.lower()
    assert choices['protagonis'].lower() in s.lower()
    assert choices['insiden'].lower() in s.lower()
    assert choices['twist'].lower() in s.lower()


def _test_build_story_from_choices_random():
    # Memanggil tanpa pilihan harus mengembalikan string non-empty
    s = build_story_from_choices({})
    assert isinstance(s, str) and len(s) > 0


def _run_tests():
    print("Menjalankan test otomatis (non-interactive)...")
    _test_build_story_from_choices_full_match()
    _test_build_story_from_choices_random()
    print("Semua test lulus.")


def main():
    # Cek apakah stdin adalah tty (mendukung interactive input). Jika tidak, jalankan test.
    interactive = False
    try:
        interactive = sys.stdin.isatty()
    except Exception:
        interactive = False

    if interactive:
        mulai_cerita_interactive()
    else:
        # Non-interactive: jalankan test dan tunjukkan dua contoh cerita
        _run_tests()
        print("\nContoh cerita (acak):\n")
        print(build_story_from_choices({}))
        print("\nContoh cerita (pilihan spesifik):\n")
        example = {
            'setting': 'sekolah tua yang lampunya berkedip dan koridornya panjang gelap.',
            'protagonis': 'penjaga malam yang mulai curiga ada sesuatu yang mengikutinya.',
        }
        print(build_story_from_choices(example))


if __name__ == '__main__':
    main()
