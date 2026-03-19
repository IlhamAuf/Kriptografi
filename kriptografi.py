def vigenere_encrypt(plaintext, key):
    """
    Mengenkripsi teks menggunakan Vigenere Cipher.

    Args:
        plaintext (str): Teks asli yang akan dienkripsi.
        key (str): Kata kunci untuk enkripsi.

    Returns:
        str: Teks yang terenkripsi (ciphertext).
    """
    ciphertext = []
    key_index = 0
    # Pastikan key hanya berisi huruf alfabet dan ubah ke huruf kapital
    processed_key = ''.join(filter(str.isalpha, key)).upper()

    if not processed_key:
        print("Peringatan: Kata kunci tidak mengandung huruf alfabet. Tidak ada enkripsi yang dilakukan.")
        return plaintext

    for char in plaintext:
        if char.isalpha():
            # Tentukan offset berdasarkan huruf kunci saat ini
            # 'A' = 0, 'B' = 1, dst.
            key_char_offset = ord(processed_key[key_index % len(processed_key)]) - ord('A')

            if char.isupper():
                # Enkripsi huruf kapital
                encrypted_char_code = (ord(char) - ord('A') + key_char_offset) % 26 + ord('A')
            else:
                # Enkripsi huruf kecil
                encrypted_char_code = (ord(char) - ord('a') + key_char_offset) % 26 + ord('a')

            ciphertext.append(chr(encrypted_char_code))
            key_index += 1 # Pindah ke huruf kunci berikutnya
        else:
            # Karakter non-alfabetik tetap tidak berubah
            ciphertext.append(char)
            
    return "".join(ciphertext)

def vigenere_decrypt(ciphertext, key):
    """
    Mendekripsi teks menggunakan Vigenere Cipher.

    Args:
        ciphertext (str): Teks terenkripsi.
        key (str): Kata kunci untuk dekripsi.

    Returns:
        str: Teks asli yang telah didekripsi.
    """
    plaintext = []
    key_index = 0
    # Pastikan key hanya berisi huruf alfabet dan ubah ke huruf kapital
    processed_key = ''.join(filter(str.isalpha, key)).upper()

    if not processed_key:
        print("Peringatan: Kata kunci tidak mengandung huruf alfabet. Tidak ada dekripsi yang dilakukan.")
        return ciphertext

    for char in ciphertext:
        if char.isalpha():
            # Tentukan offset berdasarkan huruf kunci saat ini
            key_char_offset = ord(processed_key[key_index % len(processed_key)]) - ord('A')

            if char.isupper():
                # Dekripsi huruf kapital
                # Pergeseran balik: (x - shift + 26) % 26
                decrypted_char_code = (ord(char) - ord('A') - key_char_offset + 26) % 26 + ord('A')
            else:
                # Dekripsi huruf kecil
                decrypted_char_code = (ord(char) - ord('a') - key_char_offset + 26) % 26 + ord('a')
            
            plaintext.append(chr(decrypted_char_code))
            key_index += 1 # Pindah ke huruf kunci berikutnya
        else:
            # Karakter non-alfabetik tetap tidak berubah
            plaintext.append(char)

    return "".join(plaintext)

def main():
    print("Program Vigenere Cipher")
    print("-----------------------")

    while True:
        mode = input("Pilih mode (enkripsi/dekripsi/keluar): ").lower()

        if mode == 'keluar':
            print("Terima kasih telah menggunakan program ini!")
            break
        elif mode == 'enkripsi':
            plaintext = input("Masukkan teks yang akan dienkripsi: ")
            key = input("Masukkan kata kunci (hanya huruf): ")
            if not key.strip(): # Memeriksa jika key kosong atau hanya spasi
                print("Kata kunci tidak boleh kosong. Silakan coba lagi.")
                continue
            
            ciphertext = vigenere_encrypt(plaintext, key)
            print(f"Teks asli    : {plaintext}")
            print(f"Kata Kunci   : {key}")
            print(f"Chipertext   : {ciphertext}")
        elif mode == 'dekripsi':
            ciphertext = input("Masukkan teks yang akan didekripsi: ")
            key = input("Masukkan kata kunci (hanya huruf): ")
            if not key.strip(): # Memeriksa jika key kosong atau hanya spasi
                print("Kata kunci tidak boleh kosong. Silakan coba lagi.")
                continue

            decrypted_text = vigenere_decrypt(ciphertext, key)
            print(f"Chipertext   : {ciphertext}")
            print(f"Kata Kunci   : {key}")
            print(f"Teks dekripsi: {decrypted_text}")
        else:
            print("Mode tidak valid. Silakan pilih 'enkripsi', 'dekripsi', atau 'keluar'.")
        print("\n")

if __name__ == "__main__":
    main()