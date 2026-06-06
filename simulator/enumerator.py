import os

TARGET_EXTENSIONS = ['.txt', '.pdf', '.jpg', '.png', '.docx']

def enumerate_files(sandbox_path):
    """Scan sandbox folder for target files. Never leaves sandbox."""
    targets = []
    sandbox_path = os.path.abspath(sandbox_path)

    for root, dirs, files in os.walk(sandbox_path):
        for file in files:
            if any(file.endswith(ext) for ext in TARGET_EXTENSIONS):
                targets.append(os.path.join(root, file))

    print(f"[ENUM] Found {len(targets)} target files")
    return targets