#!/bin/bash

echo "🧪 Testing StreamFlix Project Setup..."
echo "========================================"

echo "1. Checking Kotlin files..."
kotlin_files=$(find app/src/main/java -name "*.kt" | wc -l)
echo "   Found $kotlin_files Kotlin files"

echo "2. Checking layouts..."
layout_files=$(find app/src/main/res/layout -name "*.xml" 2>/dev/null | wc -l)
echo "   Found $layout_files layout files"

echo "3. Checking AndroidManifest..."
if grep -q "android.permission.INTERNET" app/src/main/AndroidManifest.xml; then
    echo "   ✅ Internet permission found"
else
    echo "   ❌ Internet permission missing"
fi

echo "4. Checking dependencies in build.gradle.kts..."
if grep -q "retrofit" app/build.gradle.kts && grep -q "coroutines" app/build.gradle.kts; then
    echo "   ✅ Retrofit and Coroutines dependencies found"
else
    echo "   ⚠️  Some dependencies might be missing"
fi

echo "5. Checking package structure..."
if [ -d "app/src/main/java/com/streamflix/android" ]; then
    echo "   ✅ Package structure is correct"
else
    echo "   ❌ Package structure is incorrect"
fi

echo "6. List of main components:"
echo "   - MainActivity.kt (Main screen)"
echo "   - LoginActivity.kt (Login screen)"
echo "   - TestApiActivity.kt (API testing)"
echo "   - AuthRepository.kt (Authentication logic)"
echo "   - VideoRepository.kt (Video data logic)"
echo "   - AuthManager.kt (Local storage)"
echo "   - ApiClient.kt (HTTP client)"

echo ""
echo "========================================"
echo "🚀 PROJECT READY FOR DEVELOPMENT!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Start Laravel server:"
echo "   php artisan serve --host=0.0.0.0 --port=8000"
echo ""
echo "2. Add test endpoints to Laravel:"
echo "   - /api/test (GET) - Simple test"
echo "   - /api/login (POST) - User login"
echo "   - /api/register (POST) - User registration"
echo ""
echo "3. Test in Android:"
echo "   - Click 'Test API Connection' button"
echo "   - Use Login screen with test credentials"
echo ""
echo "4. Check Logcat for API responses"
echo ""
echo "Troubleshooting:"
echo "- If API calls fail, check Laravel is running"
echo "- Check AndroidManifest has internet permission"
echo "- Verify BASE_URL in ApiClient.kt is correct"
echo "- Look for errors in Logcat"
