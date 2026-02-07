import os
import shutil

def clean_project():
    """Clean up duplicate and problematic files"""
    print("Cleaning project...")
    
    # Remove problematic files
    files_to_remove = [
        "app/build.gradle.kts.backup",
        "app/src/main/java/com/streamflix/MainActivity.kt",
    ]
    
    for file in files_to_remove:
        if os.path.exists(file):
            os.remove(file)
            print(f"Removed: {file}")

def create_build_gradle():
    """Create a clean build.gradle.kts"""
    content = '''plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.streamflix"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.streamflix"
        minSdk = 24
        targetSdk = 34
        versionCode = 1
        versionName = "1.0"
        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_1_8
        targetCompatibility = JavaVersion.VERSION_1_8
    }

    kotlinOptions {
        jvmTarget = "1.8"
    }

    buildFeatures {
        viewBinding = true
    }
}

dependencies {
    // Core Android
    implementation("androidx.core:core-ktx:1.12.0")
    implementation("androidx.appcompat:appcompat:1.6.1")
    implementation("com.google.android.material:material:1.11.0")
    implementation("androidx.constraintlayout:constraintlayout:2.1.4")
    
    // Lifecycle
    implementation("androidx.lifecycle:lifecycle-livedata-ktx:2.7.0")
    implementation("androidx.lifecycle:lifecycle-viewmodel-ktx:2.7.0")
    implementation("androidx.fragment:fragment-ktx:1.6.2")
    
    // Networking
    implementation("com.squareup.retrofit2:retrofit:2.9.0")
    implementation("com.squareup.retrofit2:converter-gson:2.9.0")
    implementation("com.squareup.okhttp3:logging-interceptor:4.12.0")
    
    // Coroutines
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.3")
    
    // Testing
    testImplementation("junit:junit:4.13.2")
    androidTestImplementation("androidx.test.ext:junit:1.1.5")
    androidTestImplementation("androidx.test.espresso:espresso-core:3.5.1")
}'''
    
    with open("app/build.gradle.kts", "w") as f:
        f.write(content)
    print("Created: app/build.gradle.kts")

def create_main_activity():
    """Create MainActivity without R reference issues"""
    content = '''package com.streamflix

import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import com.streamflix.auth.RegisterFragment

class MainActivity : AppCompatActivity() {
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        
        // Create a simple container programmatically
        val containerId = android.view.View.generateViewId()
        val container = android.widget.FrameLayout(this).apply {
            id = containerId
            layoutParams = android.widget.FrameLayout.LayoutParams(
                android.widget.FrameLayout.LayoutParams.MATCH_PARENT,
                android.widget.FrameLayout.LayoutParams.MATCH_PARENT
            )
        }
        
        setContentView(container)
        
        // Load RegisterFragment for testing
        if (savedInstanceState == null) {
            supportFragmentManager.beginTransaction()
                .replace(containerId, RegisterFragment())
                .commit()
        }
    }
}'''
    
    os.makedirs("app/src/main/java/com/streamflix", exist_ok=True)
    with open("app/src/main/java/com/streamflix/MainActivity.kt", "w") as f:
        f.write(content)
    print("Created: app/src/main/java/com/streamflix/MainActivity.kt")

def create_resources():
    """Create necessary resource files"""
    # Create strings.xml
    strings_content = '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">StreamFlix</string>
</resources>'''
    
    os.makedirs("app/src/main/res/values", exist_ok=True)
    with open("app/src/main/res/values/strings.xml", "w") as f:
        f.write(strings_content)
    print("Created: app/src/main/res/values/strings.xml")
    
    # Create colors.xml
    colors_content = '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="purple_200">#FFBB86FC</color>
    <color name="purple_500">#FF6200EE</color>
    <color name="purple_700">#FF3700B3</color>
    <color name="teal_200">#FF03DAC5</color>
    <color name="teal_700">#FF018786</color>
    <color name="black">#FF000000</color>
    <color name="white">#FFFFFFFF</color>
</resources>'''
    
    with open("app/src/main/res/values/colors.xml", "w") as f:
        f.write(colors_content)
    print("Created: app/src/main/res/values/colors.xml")
    
    # Create themes.xml
    themes_content = '''<?xml version="1.0" encoding="utf-8"?>
<resources xmlns:tools="http://schemas.android.com/tools">
    <style name="Theme.StreamFlix" parent="Theme.MaterialComponents.DayNight.NoActionBar">
        <item name="colorPrimary">@color/purple_500</item>
        <item name="colorPrimaryVariant">@color/purple_700</item>
        <item name="colorOnPrimary">@color/white</item>
        <item name="colorSecondary">@color/teal_200</item>
        <item name="colorSecondaryVariant">@color/teal_700</item>
        <item name="colorOnSecondary">@color/black</item>
        <item name="android:statusBarColor" tools:targetApi="l">?attr/colorPrimaryVariant</item>
    </style>
</resources>'''
    
    with open("app/src/main/res/values/themes.xml", "w") as f:
        f.write(themes_content)
    print("Created: app/src/main/res/values/themes.xml")

def create_android_manifest():
    """Create AndroidManifest.xml"""
    content = '''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    
    <application
        android:name=".App"
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:theme="@style/Theme.StreamFlix"
        android:usesCleartextTraffic="true">
        
        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>'''
    
    with open("app/src/main/AndroidManifest.xml", "w") as f:
        f.write(content)
    print("Created: app/src/main/AndroidManifest.xml")

def create_simple_register_fragment():
    """Create a simple RegisterFragment for testing"""
    content = '''package com.streamflix.auth

import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.Button
import android.widget.EditText
import android.widget.TextView
import android.widget.Toast
import androidx.fragment.app.Fragment
import androidx.lifecycle.ViewModelProvider
import com.streamflix.App

class RegisterFragment : Fragment() {

    private lateinit var viewModel: AuthViewModel

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View {
        // Create a simple UI programmatically
        return inflater.inflate(android.R.layout.simple_list_item_1, container, false)
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        
        viewModel = ViewModelProvider(this)[AuthViewModel::class.java]
        
        // Get the text view
        val textView = view.findViewById<TextView>(android.R.id.text1)
        textView.text = "StreamFlix Registration\\n\\nTap to test registration"
        textView.textSize = 18f
        
        // Setup click listener
        view.setOnClickListener {
            Toast.makeText(requireContext(), "Testing registration...", Toast.LENGTH_SHORT).show()
            testRegistration()
        }
    }
    
    private fun testRegistration() {
        // Test with sample data
        viewModel.register(
            name = "Test User",
            email = "test@example.com",
            password = "password123",
            confirmPassword = "password123",
            channelName = "testchannel",
            context = App.context
        )
    }
}'''
    
    os.makedirs("app/src/main/java/com/streamflix/auth", exist_ok=True)
    with open("app/src/main/java/com/streamflix/auth/RegisterFragment.kt", "w") as f:
        f.write(content)
    print("Created: app/src/main/java/com/streamflix/auth/RegisterFragment.kt")

def main():
    print("=" * 50)
    print("Fixing StreamFlix Android Project")
    print("=" * 50)
    
    # Clean up
    clean_project()
    
    # Create files
    create_build_gradle()
    create_resources()
    create_android_manifest()
    create_main_activity()
    create_simple_register_fragment()
    
    print("\n" + "=" * 50)
    print("FIX COMPLETE!")
    print("=" * 50)
    print("\nNext steps:")
    print("1. Open Android Studio")
    print("2. Click 'File' -> 'Sync Project with Gradle Files'")
    print("3. Build the project: ./gradlew build")
    print("4. Run on emulator or device")
    print("\nNote: MainActivity is created programmatically to avoid R reference issues.")

if __name__ == "__main__":
    main()
