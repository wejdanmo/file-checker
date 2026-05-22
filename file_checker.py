import os

def check_file(file_path):
    print(f"\n🔍 Checking file: {file_path}")
    
    if not os.path.exists(file_path):
        print("❌ File not found!")
        return
    
    file_name = os.path.basename(file_path)
    extension = os.path.splitext(file_name)[1].lower()
    
    suspicious = ['.exe', '.bat', '.vbs', '.ps1', '.cmd', '.scr']
    
    size = os.path.getsize(file_path)
    
    print(f"📄 File name: {file_name}")
    print(f"📦 File size: {size} bytes")
    print(f"🔖 Extension: {extension}")
    
    if extension in suspicious:
        print("⚠️ Warning: This file is suspicious!")
    else:
        print("✅ File looks safe")

file_path = input("\nEnter file path: ")
check_file(file_path)
