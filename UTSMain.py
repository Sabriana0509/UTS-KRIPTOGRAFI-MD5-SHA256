import hashlib
import json
import os

FILE_DATA = "users.json"


# Fungsi hashing
def hash_md5(password):
    return hashlib.md5(password.encode()).hexdigest()


def hash_sha256(password):
    return hashlib.sha256(password.encode()).hexdigest()


# Load data user
def load_users():
    if not os.path.exists(FILE_DATA):
        return {}

    with open(FILE_DATA, "r") as file:
        return json.load(file)


# Simpan data user
def save_users(data):
    with open(FILE_DATA, "w") as file:
        json.dump(data, file, indent=4)


# Registrasi
def registrasi():
    users = load_users()

    print("\n========================================")
    print("           REGISTRASI AKUN")
    print("========================================")

    username = input("Masukkan Username : ")

    if username in users:
        print("\nUsername sudah digunakan!")
        return

    password = input("Masukkan Password : ")

    md5_hash = hash_md5(password)
    sha256_hash = hash_sha256(password)

    print("\n========== HASIL HASHING ==========")

    print("\nPassword Asli :")
    print(password)

    print("\nMD5 :")
    print(md5_hash)

    print("\nSHA-256 :")
    print(sha256_hash)

    users[username] = {
        "md5": md5_hash,
        "sha256": sha256_hash
    }

    save_users(users)

    print("\nRegistrasi berhasil!")
    print("Data pengguna telah disimpan.")


# Login
def login():
    users = load_users()

    print("\n========================================")
    print("                LOGIN")
    print("========================================")

    username = input("Username : ")
    password = input("Password : ")

    if username not in users:
        print("\nUser tidak ditemukan!")
        return

    md5_input = hash_md5(password)
    sha256_input = hash_sha256(password)

    md5_db = users[username]["md5"]
    sha256_db = users[username]["sha256"]

    print("\n======= VERIFIKASI LOGIN =======")

    print("\nStatus MD5 :")
    print("COCOK" if md5_input == md5_db else "TIDAK COCOK")

    print("\nStatus SHA-256 :")
    print("COCOK" if sha256_input == sha256_db else "TIDAK COCOK")

    if md5_input == md5_db and sha256_input == sha256_db:
        print("\n========================================")
        print("          LOGIN BERHASIL")
        print("========================================")
        print(f"Selamat datang, {username}!")
    else:
        print("\n========================================")
        print("            LOGIN GAGAL")
        print("========================================")
        print("Password yang dimasukkan salah.")


# Lihat Data User
def lihat_data():
    users = load_users()

    print("\n========================================")
    print("           DATA PENGGUNA")
    print("========================================")

    if not users:
        print("Belum ada data pengguna.")
        return

    for username, data in users.items():
        print(f"\nUsername : {username}")

        print("\nMD5 :")
        print(data["md5"])

        print("\nSHA-256 :")
        print(data["sha256"])

        print("\n----------------------------------------")


# Menu Utama
def main():
    while True:
        print("\n========================================")
        print("     SISTEM LOGIN MD5 DAN SHA-256")
        print("========================================")

        print("1. Registrasi")
        print("2. Login")
        print("3. Lihat Data User")
        print("4. Keluar")

        pilihan = input("\nPilih Menu : ")

        if pilihan == "1":
            registrasi()

        elif pilihan == "2":
            login()

        elif pilihan == "3":
            lihat_data()

        elif pilihan == "4":
            print("\nProgram selesai.")
            break

        else:
            print("\nPilihan tidak valid!")


if __name__ == "__main__":
    main()