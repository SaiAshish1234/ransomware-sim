import os

RANSOM_NOTE = """
YOUR FILES HAVE BEEN ENCRYPTED
================================
[SIMULATION — This is a research project, not real ransomware]

All your files have been encrypted with AES-128.
To restore them, you need the decryption key.

In a real attack, instructions to pay would appear here.
Key ID: {key_id}
"""

def drop_note(sandbox_path, key_id):
    note_path = os.path.join(sandbox_path, 'README_RESTORE.txt')
    with open(note_path, 'w') as f:
        f.write(RANSOM_NOTE.format(key_id=key_id))
    print(f"[NOTE] Ransom note dropped at {note_path}")