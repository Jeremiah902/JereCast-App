#!/bin/bash

echo "STREAMFLIX ANDROID REGISTRATION TEST"
echo "====================================="

# Check if Laravel is running
echo -n "1. Checking Laravel API... "
if curl -s http://localhost:8000/api/test | grep -q "success"; then
    echo "✅ RUNNING"
else
    echo "❌ NOT RUNNING"
    echo "   Start Laravel: cd ~/Desktop/marine/streamflix && php artisan serve"
    exit 1
fi

# Check for emulator
echo -n "2. Checking Android emulator... "
if adb devices | grep -q "device$"; then
    echo "✅ FOUND"
    EMULATOR_FOUND=true
else
    echo "⚠ NOT FOUND"
    EMULATOR_FOUND=false
fi

if [ "$EMULATOR_FOUND" = true ]; then
    echo "3. Installing Android app..."
    ./gradlew installDebug
    
    if [ $? -eq 0 ]; then
        echo "✅ App installed successfully!"
        echo ""
        echo "📱 TEST INSTRUCTIONS:"
        echo "   1. Open 'StreamFlix' app on emulator"
        echo "   2. You'll see registration form with pre-filled data"
        echo "   3. Click the 'Register' button"
        echo "   4. You should see a success Toast message!"
        echo ""
        echo "🔍 MONITORING:"
        echo "   To see logs: adb logcat | grep -i streamflix"
        echo "   Laravel logs: tail -f ~/Desktop/marine/streamflix/storage/logs/laravel.log"
    else
        echo "❌ App installation failed"
    fi
else
    echo ""
    echo "⚠ NO EMULATOR - Manual testing required:"
    echo "   1. Start an emulator from Android Studio"
    echo "   2. Run: ./gradlew installDebug"
    echo "   3. Open StreamFlix app on emulator"
    echo "   4. Test registration"
fi

echo ""
echo "====================================="
echo "Laravel API URL for Android: http://10.0.2.2:8000/"
echo "Test API directly: curl -X POST http://localhost:8000/api/register ..."
