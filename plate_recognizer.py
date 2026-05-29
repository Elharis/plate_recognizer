import sys

class PlateRecognizerTM:
    def __init__(self, tape_string):
        # Bandın sonuna boşluk karakterleri (_) ekliyoruz. 
        # Uzunluk kontrolü için bu boşluğa ulaşılması şarttır.
        self.tape = list(tape_string) + ['_'] * 5 
        self.head = 0
        self.state = 'q0'
        self.history = []

    def log_step(self, read_sym, write_sym, move):
        # Okuma kafasını [ ] ile bant üzerinde göster
        left_part = "".join(self.tape[:self.head])
        head_part = f"[{self.tape[self.head]}]"
        right_part = "".join(self.tape[self.head+1:]).rstrip('_')
        full_tape_str = left_part + head_part + right_part
        
        # Simülasyon adımlarını logla
        log_entry = f"{self.state:<10} | {read_sym:<4} | {write_sym:<4} | {move:<4} | {full_tape_str}"
        self.history.append(log_entry)

    def run(self):
        digits = "0123456789"
        uppercase_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        # Makine Kabul veya Red durumuna geçene kadar çalışır
        while self.state not in ['q_accept', 'q_reject']:
            char = self.tape[self.head]

            # q0: İlk karakter RAKAM olmalı
            if self.state == 'q0':
                if char in digits:
                    self.log_step(char, char, 'R')
                    self.state = 'q1'
                    self.head += 1
                else:
                    self.log_step(char, char, 'S')
                    self.state = 'q_reject'

            # q1: İkinci karakter RAKAM olmalı
            elif self.state == 'q1':
                if char in digits:
                    self.log_step(char, char, 'R')
                    self.state = 'q2'
                    self.head += 1
                else:
                    self.log_step(char, char, 'S')
                    self.state = 'q_reject'

            # q2: Üçüncü karakter BÜYÜK HARF olmalı
            elif self.state == 'q2':
                if char in uppercase_letters:
                    self.log_step(char, char, 'R')
                    self.state = 'q3'
                    self.head += 1
                else:
                    self.log_step(char, char, 'S')
                    self.state = 'q_reject'

            # q3: Dördüncü karakter BÜYÜK HARF olmalı
            elif self.state == 'q3':
                if char in uppercase_letters:
                    self.log_step(char, char, 'R')
                    self.state = 'q4'
                    self.head += 1
                else:
                    self.log_step(char, char, 'S')
                    self.state = 'q_reject'

            # q4: Beşinci karakter RAKAM olmalı
            elif self.state == 'q4':
                if char in digits:
                    self.log_step(char, char, 'R')
                    self.state = 'q5'
                    self.head += 1
                else:
                    self.log_step(char, char, 'S')
                    self.state = 'q_reject'

            # q5: Altıncı karakter RAKAM olmalı
            elif self.state == 'q5':
                if char in digits:
                    self.log_step(char, char, 'R')
                    self.state = 'q6'
                    self.head += 1
                else:
                    self.log_step(char, char, 'S')
                    self.state = 'q_reject'

            # q6: Yedinci karakter RAKAM olmalı
            elif self.state == 'q6':
                if char in digits:
                    self.log_step(char, char, 'R')
                    self.state = 'q7'
                    self.head += 1
                else:
                    self.log_step(char, char, 'S')
                    self.state = 'q_reject'

            # q7: Fazladan karakter kontrolü. 
            # Yedinci karakterden sonrası mutlaka boşluk (_) olmalıdır.
            elif self.state == 'q7':
                if char == '_':
                    self.log_step(char, char, 'S')
                    self.state = 'q_accept'
                else:
                    self.log_step(char, char, 'S')
                    self.state = 'q_reject'

        # Sonuç Kararı
        return "KABUL" if self.state == 'q_accept' else "RED"

def main():
    while True:
        print("\n=== Turing Makinesi Plaka Tanıyıcı (NNLLNNN) ===")
        plaka = input("Plaka Giriniz: ").strip()
        
        if not plaka:
            print("Boş giriş yaptınız.")
            continue

        tm = PlateRecognizerTM(plaka)
        sonuc = tm.run()

        print("\n" + "="*50)
        print(f"{'DURUM':<10} | {'OKU':<4} | {'YAZ':<4} | {'YÖN':<4} | BANT")
        print("="*50)
        for step in tm.history:
            print(step)
            
        print("==================================================")
        print(f"GİRDİ (PLAKA): {plaka}")
        print(f"SONUÇ        : {sonuc}")
        print("==================================================\n")

        devam = input("Yeni bir plaka test etmek ister misiniz? (E/H): ").strip().upper()
        if devam != 'E':
            print("Program kapatılıyor...")
            break

if __name__ == "__main__":
    main()
