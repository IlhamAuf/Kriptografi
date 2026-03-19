def caesar_cipher_encrypt(text, shift):
    """
    Mengenkripsi teks menggunakan Caesar Cipher.

    Args:
        text (str): Teks yang akan dienkripsi (plaintext).
        shift (int): Jumlah pergeseran (kunci enkripsi).

    Returns:
        str: Teks yang terenkripsi (chipertext).
    """
    result = ""
    for char in text:
        if char.isalpha():  # Periksa apakah karakter adalah huruf
            start = ord('a') if char.islower() else ord('A')
            # Hitung posisi baru setelah pergeseran
            shifted_char_code = (ord(char) - start + shift) % 26 + start
            result += chr(shifted_char_code)
        else:
            result += char  # Biarkan karakter non-huruf apa adanya
    return result

def caesar_cipher_decrypt(text, shift):
    """
    Mendekripsi teks menggunakan Caesar Cipher.

    Args:
        text (str): Teks yang akan didekripsi (chipertext).
        shift (int): Jumlah pergeseran (kunci dekripsi).

    Returns:
        str: Teks yang telah didekripsi (plaintext).
    """
    # Dekripsi adalah enkripsi dengan pergeseran negatif
    return caesar_cipher_encrypt(text, -shift)

def main():
    print("Program Caesar Cipher Sederhana")
    print("-------------------------------")

    while True:
        mode = input("Pilih mode (enkripsi/dekripsi/keluar): ").lower()

        if mode == 'keluar':
            print("Terima kasih telah menggunakan program ini!")
            break
        elif mode == 'enkripsi':
            plaintext = input("Masukkan teks yang akan dienkripsi: ")
            try:
                shift = int(input("Masukkan jumlah pergeseran (angka bulat): "))
                ciphertext = caesar_cipher_encrypt(plaintext, shift)
                print(f"Teks asli    : {plaintext}")
                print(f"Chipertext   : {ciphertext}")
            except ValueError:
                print("Input pergeseran harus berupa angka.")
        elif mode == 'dekripsi':
            ciphertext = input("Masukkan teks yang akan didekripsi: ")
            try:
                shift = int(input("Masukkan jumlah pergeseran (angka bulat): "))
                decrypted_text = caesar_cipher_decrypt(ciphertext, shift)
                print(f"Chipertext   : {ciphertext}")
                print(f"Teks dekripsi: {decrypted_text}")
            except ValueError:
                print("Input pergeseran harus berupa angka.")
        else:
            print("Mode tidak valid. Silakan pilih 'enkripsi', 'dekripsi', atau 'keluar'.")
        print("\n")

if __name__ == "__main__":
    main()