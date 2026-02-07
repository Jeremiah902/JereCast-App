#!/usr/bin/env python3
import os
import sys

print("🔍 Verifying StreamFlix Android Project Setup...")
print("="*60)

# List of required files
required_files = [
    "app/src/main/java/com/streamflix/android/data/models/User.kt",
    "app/src/main/java/com/streamflix/android/data/models/Video.kt",
    "app/src/main/java/com/streamflix/android/data/models/ApiResponse.kt",
    "app/src/main/java/com/streamflix/android/data/api/ApiClient.kt",
    "app/src/main/java/com/streamflix/android/data/api/AuthApiService.kt",
    "app/src/main/java/com/streamflix/android/data/api/VideoApiService.kt",
    "app/src/main/java/com/streamflix/android/data/repository/AuthRepository.kt",
    "app/src/main/java/com/streamflix/android/data/repository/VideoRepository.kt",
    "app/src/main/java/com/streamflix/android/utils/AuthManager.kt",
    "app/src/main/java/com/streamflix/android/ui/MainActivity.kt",
    "app/src/main/res/layout/activity_main.xml",
    "app/src/main/AndroidManifest.xml",
    "app/build.gradle.kts"
]

all_good = True

for file_path in required_files:
    if os.path.exists(file_path):
        print(f"✅ {file_path}")
    else:
        print(f"❌ {file_path} - MISSING")
        all_good = False

print("\n" + "="*60)
print("DEPENDENCIES CHECK")
print("="*60)

# Check build.gradle for required dependencies
dependencies_to_check = [
    "retrofit",
    "okhttp",
    "coroutines"
]

try:
    with open("app/build.gradle.kts", "r") as f:
        gradle_content = f.read()
        
    for dep in dependencies_to_check:
        if dep in gradle_content.lower():
            print(f"✅ {dep.upper()} dependency found")
        else:
            print(f"⚠️  {dep.upper()} dependency might be missing")
except:
    print("⚠️  Could not read build.gradle.kts")

print("\n" + "="*60)
print("PROJECT STRUCTURE")
print("="*60)

def list_kotlin_files(directory):
    kotlin_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.kt'):
                kotlin_files.append(os.path.join(root, file))
    return kotlin_files

kotlin_files = list_kotlin_files("app/src/main/java")
print(f"Total Kotlin files: {len(kotlin_files)}")
for file in sorted(kotlin_files):
    print(f"  📄 {file}")

print("\n" + "="*60)
if all_good:
    print("🎉 SETUP VERIFICATION COMPLETE - ALL GOOD!")
else:
    print("⚠️  SOME FILES ARE MISSING - CHECK ABOVE")
print("="*60)

print("\n📋 QUICK START GUIDE:")
print("1. Laravel Setup:")
print("   cd /path/to/your/laravel/project")
print("   composer require laravel/sanctum")
print("   php artisan vendor:publish --provider=\"Laravel\\\\Sanctum\\\\SanctumServiceProvider\"")
print("   php artisan migrate")
print("   php artisan serve --host=0.0.0.0 --port=8000")
print("\n2. Android Setup:")
print("   Open Android Studio")
print("   Open this project folder")
print("   Sync Gradle (File > Sync Project with Gradle Files)")
print("   Build Project (Build > Make Project)")
print("   Run on emulator (Run > Run 'app')")
print("\n3. Test Connection:")
print("   In emulator browser: http://10.0.2.2:8000/api/test")
print("   Or add test endpoints from laravel_test_endpoint.md")
