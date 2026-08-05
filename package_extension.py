import zipfile
import os

folder_path = r'd:\TITAN_AI\zitiergebot-chrome-extension'
zip_path = r'd:\TITAN_AI\Zitiergebot-Schriftsatzpruefer-Chrome-Extension.zip'

with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if not file.endswith('.py'): # exclude python helper script
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, folder_path)
                zipf.write(full_path, rel_path)
                print(f"Added: {rel_path}")

print(f"✅ Zip archive created successfully at: {zip_path}")
