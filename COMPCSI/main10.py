import random
import time
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def explain_levels():
    print("=== Pilih Level Quiz Matematika ===\n")
    print("1) Easy   - Angka kecil (1-10). Operasi: penjumlahan & pengurangan.")
    print("   Cocok untuk pemula atau pemanasan.")
    print("2) Medium - Angka sedang (1-50). Operasi: +, -, perkalian.")
    print("   Cocok untuk tantangan menengah.")
    print("3) Hard   - Angka besar (1-200). Operasi: +, -, ×, ÷ (hasil pembagian bulat).")
    print("   Cocok untuk latihan cepat & soal sulit.\n")

def choose_level():
    explain_levels()
    while True:
        choice = input("Pilih level (1=Easy, 2=Medium, 3=Hard). Default 1: ").strip()
        if choice == '':
            return '1'
        if choice in ('1','2','3'):
            return choice
        print("Input tidak valid, masukkan 1, 2, atau 3.")

def generate_operands_and_answer(level):
    """Buat soal sesuai level; pembagian dibuat menghasilkan integer di level Hard."""
    if level == '1':  # Easy
        a = random.randint(1, 10)
        b = random.randint(1, 10)
        ops = ['+', '-']
    elif level == '2':  # Medium
        a = random.randint(1, 50)
        b = random.randint(1, 50)
        ops = ['+', '-', '*']
    else:  # Hard
        ops = ['+', '-', '*', '/']
        # range lebih besar untuk hard; pembagian dibuat agar habis dibagi
        if random.choice(ops) == '/':
            b = random.randint(2, 20)
            factor = random.randint(1, 10)
            a = b * factor
            op = '/'
        else:
            a = random.randint(1, 200)
            b = random.randint(1, 200)
            op = random.choice(['+', '-', '*'])
        # handle division case already set op
        if op == '/':
            answer = a // b
            text = f"{a} / {b} = ? (bulat)"
            return text, answer
    # For non-division cases:
    op = random.choice(ops) if level != '3' else op if 'op' in locals() else random.choice(ops[:-1])
    if op == '+':
        answer = a + b
    elif op == '-':
        answer = a - b
    elif op == '*':
        answer = a * b
    text = f"{a} {op} {b} = ?"
    return text, answer

def make_choices(correct_answer):
    """Buat 4 pilihan unik (1 benar + 3 distractor)."""
    choices = {correct_answer}
    attempts = 0
    while len(choices) < 4 and attempts < 200:
        attempts += 1
        if abs(correct_answer) <= 10:
            delta = random.randint(-6, 6)
        else:
            pct = max(1, int(abs(correct_answer) * 0.18))
            delta = random.randint(-pct, pct)
        distractor = correct_answer + delta
        if distractor == correct_answer:
            distractor = correct_answer + random.choice([-3, -2, -1, 1, 2, 3, 5, 7])
        choices.add(distractor)
    while len(choices) < 4:
        choices.add(correct_answer + random.randint(1, 10))
    choices_list = list(choices)
    random.shuffle(choices_list)
    return choices_list

def ask_question(q_num, total, q_text, choices):
    clear_screen()
    print(f"Soal {q_num}/{total}\n")
    print(q_text)
    for i, c in enumerate(choices, start=1):
        print(f"  {i}. {c}")
    print("\nKetik 'q' untuk keluar lebih awal.")
    while True:
        ans = input("Jawaban (1-4): ").strip()
        if ans.lower() == 'q':
            return None
        if ans.isdigit() and 1 <= int(ans) <= 4:
            return int(ans) - 1
        print("Input tidak valid. Masukkan 1-4 atau 'q'.")

def run_quiz():
    clear_screen()
    level = choose_level()
    # jumlah soal
    n = input("Berapa soal yang ingin dikerjakan? (default 10): ").strip()
    if not (n.isdigit() and int(n) > 0):
        n_questions = 10
    else:
        n_questions = int(n)

    score = 0
    asked = 0
    start_time = time.time()

    for i in range(1, n_questions + 1):
        q_text, correct = generate_operands_and_answer(level)
        choices = make_choices(correct)

        # tampilkan soal
        user_idx = ask_question(i, n_questions, q_text, choices)
        if user_idx is None:
            print("\nKeluar dari kuis...")
            time.sleep(1.0)
            break

        chosen = choices[user_idx]
        asked += 1
        if chosen == correct:
            print("\n✅ Benar!")
            score += 10
        else:
            print(f"\n❌ Salah. Jawaban benar: {correct}")

        # delay sebelum soal berikutnya agar pengguna sempat membaca hasil
        time.sleep(1.2)

    elapsed = time.time() - start_time
    clear_screen()
    print("=== HASIL AKHIR ===")
    print(f"Level          : {'Easy' if level=='1' else 'Medium' if level=='2' else 'Hard'}")
    print(f"Soal terjawab   : {asked}")
    print(f"Skor            : {score}")
    if asked:
        correct_count = score // 10
        pct = (correct_count / asked) * 100
        print(f"Benar           : {correct_count}/{asked} ({pct:.1f}%)")
    print(f"Waktu total     : {elapsed:.1f} detik")
    print("\nTerima kasih sudah bermain!")

if __name__ == "__main__":
    run_quiz()
