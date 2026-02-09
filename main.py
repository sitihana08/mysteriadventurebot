import time
import random

def tampilkan_teks_dramatis(teks):
    """Fungsi untuk menampilkan teks dengan jeda 0.5 detik per baris untuk efek dramatis"""
    print(teks)
    time.sleep(0.5)

def tampilkan_pedang():
    """Menampilkan ASCII art pedang saat pemain menang"""
    pedang = """
    ⚔️ ⚔️ ⚔️ KEMENANGAN! ⚔️ ⚔️ ⚔️
            |
            |
           / \\
          /   \\
         /     \\
        /       \\
       /         \\
      /___________|
           | |
           | |
          _| |_
    """
    print(pedang)
    time.sleep(0.5)

def tampilkan_tengkorak():
    """Menampilkan ASCII art tengkorak saat pemain kalah"""
    tengkorak = """
    ☠️ ☠️ ☠️ GAME OVER! ☠️ ☠️ ☠️
           _____
          |     |
          | O_O |
          |  >  |
          |_____|
            |||
           _|||_
    """
    print(tengkorak)
    time.sleep(0.5)

def puzzle_tebak_angka(nama_jalur):
    """Mini puzzle tebak angka untuk akses jalur"""
    tampilkan_teks_dramatis(f"\n>>> PUZZLE MASUK KE {nama_jalur.upper()} <<<")
    tampilkan_teks_dramatis("Sebuah pintu misterius menghalangi jalan Anda...")
    tampilkan_teks_dramatis("Anda harus menjawab puzzle untuk melanjutkan!")
    
    angka_rahasia = random.randint(1, 10)
    kesempatan = 3
    
    while kesempatan > 0:
        try:
            tebakan = int(input(f"\nTebak angka 1-10 (kesempatan: {kesempatan}): "))
            
            if tebakan == angka_rahasia:
                tampilkan_teks_dramatis("✓ BENAR! Pintu terbuka lebar...")
                return True
            elif tebakan < angka_rahasia:
                kesempatan -= 1
                if kesempatan > 0:
                    tampilkan_teks_dramatis(f"Angka Anda terlalu kecil! Coba lagi...")
            else:
                kesempatan -= 1
                if kesempatan > 0:
                    tampilkan_teks_dramatis(f"Angka Anda terlalu besar! Coba lagi...")
        except ValueError:
            tampilkan_teks_dramatis("Masukan tidak valid! Masukkan angka 1-10")
            continue
    
    tampilkan_teks_dramatis("✗ Kesempatan habis! Pintu terkunci selamanya...")
    return False

def puzzle_password(nama_jalur, password_benar, clue):
    """Mini puzzle password untuk akses jalur dengan clue"""
    tampilkan_teks_dramatis(f"\n>>> PUZZLE MASUK KE {nama_jalur.upper()} <<<")
    tampilkan_teks_dramatis("Sebuah gerbang bergetar di hadapan Anda...")
    tampilkan_teks_dramatis("Anda harus memasukkan password yang benar!")
    tampilkan_teks_dramatis(f"\n🔑 CLUE: {clue}")
    
    kesempatan = 3
    
    while kesempatan > 0:
        password = input(f"\nMasukkan password (kesempatan: {kesempatan}): ")
        
        if password == password_benar:
            tampilkan_teks_dramatis("✓ PASSWORD BENAR! Gerbang terbuka dengan gemuruh...")
            return True
        else:
            kesempatan -= 1
            if kesempatan > 0:
                tampilkan_teks_dramatis(f"Password salah! Coba lagi...")
    
    tampilkan_teks_dramatis("✗ Kesempatan habis! Gerbang terkunci selamanya...")
    return False


def game_utama():
    # Inisialisasi variabel nyawa
    nyawa = 100
    menang = False
    
    tampilkan_teks_dramatis("--- MEMULAI PETUALANGAN DIGITAL ---")
    nama = input("Siapa namamu? ")
    tampilkan_teks_dramatis(f"\nSelamat datang, {nama}!")
    tampilkan_teks_dramatis("Anda berada di persimpangan jalan yang penuh dengan misteri...")
    tampilkan_teks_dramatis(f"Nyawa Anda saat ini: {nyawa}")
    
    # Pilihan pertama: tiga jalur
    tampilkan_teks_dramatis("\n=== PILIHAN JALUR ===")
    tampilkan_teks_dramatis("Anda menemui tiga jalur yang berbeda:")
    tampilkan_teks_dramatis("1. Lembah Coding - Sebuah lembah yang penuh dengan pesan misterius")
    tampilkan_teks_dramatis("2. Gunung Bug - Sebuah gunung yang dipenuhi bug yang bahaya")
    tampilkan_teks_dramatis("3. Lab AI Terlarang - Laboratorium misterius yang penuh dengan teknologi canggih")
    
    pilihan = input("\nPilihan Anda (1, 2, atau 3): ")
    tampilkan_teks_dramatis("")
    
    # Elemen keberuntungan menggunakan random
    keberuntungan = random.randint(1, 100)
    
    # Menggunakan if-else untuk mengarahkan alur cerita
    if pilihan == "1":
        tampilkan_teks_dramatis("Anda memilih Lembah Coding...✓")
        
        # Puzzle untuk Lembah Coding - Tebak Angka
        if not puzzle_tebak_angka("Lembah Coding"):
            tampilkan_teks_dramatis("Anda tidak bisa masuk ke Lembah Coding. Petualangan berakhir!")
            tampilkan_tengkorak()
            return menang
        
        tampilkan_teks_dramatis("Langkah Anda masuk ke lembah yang indah dengan kode-kode bersinar...")
        
        if keberuntungan > 50:
            # Pemain beruntung, mendapat kristal emas
            tampilkan_teks_dramatis("Keberuntungan berpihak pada Anda! Anda menemukan Python Crystal yang bersinar!")
            tampilkan_teks_dramatis("SELAMAT! Anda berhasil menyelesaikan petualangan ini dengan selamat!")
            tampilkan_pedang()
            menang = True
            tampilkan_teks_dramatis(f"Akhir permainan - Nyawa tersisa: {nyawa}")
        else:
            # Pemain tidak beruntung, diserang trap
            tampilkan_teks_dramatis("Tiba-tiba! Sebuah trap tersembunyi meledak di hadapan Anda!")
            nyawa -= 20
            tampilkan_teks_dramatis(f"Anda terluka! Nyawa berkurang 20. Nyawa sekarang: {nyawa}")
            tampilkan_teks_dramatis("Namun dengan usaha keras, Anda berhasil escape dari lembah...")
            tampilkan_teks_dramatis(f"Akhir permainan - Nyawa tersisa: {nyawa}")
        
    elif pilihan == "2":
        tampilkan_teks_dramatis("Anda memilih Gunung Bug...✓")
        
        # Puzzle untuk Gunung Bug - Tebak Angka
        if not puzzle_tebak_angka("Gunung Bug"):
            tampilkan_teks_dramatis("Anda tidak bisa masuk ke Gunung Bug. Petualangan berakhir!")
            tampilkan_tengkorak()
            return menang
        
        tampilkan_teks_dramatis("Anda mulai mendaki gunung yang gelap dan penuh dengan bug-bug berbahaya...")
        
        if keberuntungan > 60:
            # Pemain sangat beruntung di Gunung Bug
            tampilkan_teks_dramatis("Keberuntungan luar biasa! Anda menemukan secret path yang aman!")
            tampilkan_teks_dramatis("Anda menemukan debug tool yang sangat langka dan berharga!")
            tampilkan_teks_dramatis("SELAMAT! Anda berhasil menaklukkan Gunung Bug!")
            tampilkan_pedang()
            menang = True
            tampilkan_teks_dramatis(f"Akhir permainan - Nyawa tersisa: {nyawa}")
        else:
            # Pemain diserang bug raksasa
            tampilkan_teks_dramatis("AWAS! Sebuah bug raksasa menyerang Anda!")
            nyawa -= 20
            tampilkan_teks_dramatis(f"Anda terluka! Nyawa berkurang 20. Nyawa sekarang: {nyawa}")
            
            if nyawa <= 0:
                tampilkan_teks_dramatis("Anda tidak bisa bertahan lagi...")
                tampilkan_tengkorak()
            else:
                tampilkan_teks_dramatis("Namun Anda terus berjuang dan berhasil meloloskan diri...")
                tampilkan_teks_dramatis(f"Akhir permainan - Nyawa tersisa: {nyawa}")
    
    elif pilihan == "3":
        tampilkan_teks_dramatis("Anda memilih Lab AI Terlarang...✓")
        
        # Puzzle untuk Lab AI - Password dengan clue
        if not puzzle_password("Lab AI Terlarang", "AI2026", "Kecerdasan Buatan + Tahun Sekarang"):
            tampilkan_teks_dramatis("Anda tidak bisa masuk ke Lab AI Terlarang. Petualangan berakhir!")
            tampilkan_tengkorak()
            return menang
        
        tampilkan_teks_dramatis("Anda memasuki laboratorium yang penuh dengan cahaya biru dan mesin berteknologi tinggi...")
        tampilkan_teks_dramatis("Di tengah ruangan, Anda melihat sebuah AI Super Intelligence yang sedang tertidur...")
        
        if keberuntungan > 45:
            # Pemain berhasil mengaktifkan AI dan menjadi teman
            tampilkan_teks_dramatis("Keberuntungan! AI bangun dan mengenali Anda sebagai teman, bukan musuh!")
            tampilkan_teks_dramatis("AI memberikan Anda akses ke semua pengetahuan universal!")
            tampilkan_teks_dramatis("SELAMAT! Anda berhasil menguasai Lab AI Terlarang!")
            tampilkan_pedang()
            menang = True
            tampilkan_teks_dramatis(f"Akhir permainan - Nyawa tersisa: {nyawa}")
        else:
            # AI bangun dan marah
            tampilkan_teks_dramatis("Oh tidak! AI bangun dan marah dengan kehadiran Anda!")
            tampilkan_teks_dramatis("Laser berkikiran api menyambar dari segala arah!")
            nyawa -= 30
            tampilkan_teks_dramatis(f"Anda terbakar! Nyawa berkurang 30. Nyawa sekarang: {nyawa}")
            
            if nyawa <= 0:
                tampilkan_teks_dramatis("Anda tidak bisa meloloskan diri dari serangan AI...")
                tampilkan_tengkorak()
            else:
                tampilkan_teks_dramatis("Dengan cepat Anda mengejar pintu darurat dan selamat lolos...")
                tampilkan_teks_dramatis(f"Akhir permainan - Nyawa tersisa: {nyawa}")
        
    else:
        tampilkan_teks_dramatis("Pilihan tidak valid! ✗")
        nyawa -= 20
        tampilkan_teks_dramatis(f"Karena kebingungan, Anda terjatuh! Nyawa berkurang 20. Nyawa sekarang: {nyawa}")
        tampilkan_teks_dramatis("Anda harus membuat pilihan yang tepat!")
        
        if nyawa <= 0:
            tampilkan_tengkorak()
    
    return menang


def main():
    """Fungsi utama dengan loop main lagi"""
    while True:
        game_utama()
        
        # Pertanyaan main lagi
        tampilkan_teks_dramatis("\n" + "="*40)
        ulang = input("Main lagi? (y/n): ").lower()
        tampilkan_teks_dramatis("")
        
        if ulang == "y" or ulang == "yes":
            tampilkan_teks_dramatis("Memulai petualangan baru...\n")
            continue
        elif ulang == "n" or ulang == "no":
            tampilkan_teks_dramatis("Terima kasih telah bermain! Sampai jumpa kembali!")
            break
        else:
            tampilkan_teks_dramatis("Masukan tidak valid. Permainan berakhir.")
            break
    
if __name__ == "__main__":
    main()