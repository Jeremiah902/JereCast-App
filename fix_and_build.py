#!/usr/bin/env python3
import os
import subprocess
import sys

def run_command(cmd, cwd=None):
    """Run shell command and return output"""
    print(f"Running: {cmd}")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=cwd)
        return result.stdout, result.stderr, result.returncode
    except Exception as e:
        print(f"Command failed: {e}")
        return None, str(e), 1

def fix_register_fragment():
    """Fix RegisterFragment.kt with correct token reference"""
    print("\n" + "="*60)
    print("FIXING REGISTERFRAGMENT.KT")
    print("="*60)
    
    file_path = "app/src/main/java/com/streamflix/auth/RegisterFragment.kt"
    
    # Create the correct content
    content = '''package com.streamflix.auth

import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.Toast
import androidx.fragment.app.Fragment
import androidx.lifecycle.ViewModelProvider
import com.streamflix.App
import com.streamflix.databinding.FragmentRegisterBinding

class RegisterFragment : Fragment() {

    private var _binding: FragmentRegisterBinding? = null
    private val binding get() = _binding!!
    private lateinit var viewModel: AuthViewModel

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View {
        _binding = FragmentRegisterBinding.inflate(inflater, container, false)
        return binding.root
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        
        viewModel = ViewModelProvider(this)[AuthViewModel::class.java]
        
        setupObservers()
        setupClickListeners()
        
        // Pre-fill with test data
        binding.etName.setText("Android Tester")
        binding.etEmail.setText("android_${System.currentTimeMillis() % 10000}@test.com")
        binding.etPassword.setText("password123")
        binding.etConfirmPassword.setText("password123")
        binding.etChannelName.setText("android_channel")
    }

    private fun setupObservers() {
        viewModel.loading.observe(viewLifecycleOwner) { isLoading ->
            binding.progressBar.visibility = if (isLoading) View.VISIBLE else View.GONE
            binding.btnRegister.isEnabled = !isLoading
        }

        viewModel.authState.observe(viewLifecycleOwner) { state ->
            when (state) {
                is AuthViewModel.AuthState.Success -> {
                    // CORRECT: token is in authData, not in user
                    val message = "✓ Registration successful!\\nUser: ${state.authData.user.name}\\nEmail: ${state.authData.user.email}\\nToken: ${state.authData.token.take(20)}..."
                    Toast.makeText(requireContext(), message, Toast.LENGTH_LONG).show()
                }
                
                is AuthViewModel.AuthState.Error -> {
                    Toast.makeText(requireContext(), "✗ Error: ${state.message}", Toast.LENGTH_LONG).show()
                }
                
                else -> {}
            }
        }
    }

    private fun setupClickListeners() {
        binding.btnRegister.setOnClickListener {
            val name = binding.etName.text.toString().trim()
            val email = binding.etEmail.text.toString().trim()
            val password = binding.etPassword.text.toString()
            val confirmPassword = binding.etConfirmPassword.text.toString()
            val channelName = binding.etChannelName.text.toString().trim()

            // Simple validation
            if (name.isEmpty() || email.isEmpty() || password.isEmpty()) {
                Toast.makeText(requireContext(), "Please fill all fields", Toast.LENGTH_SHORT).show()
                return@setOnClickListener
            }
            
            if (password != confirmPassword) {
                Toast.makeText(requireContext(), "Passwords don't match", Toast.LENGTH_SHORT).show()
                return@setOnClickListener
            }
            
            viewModel.register(name, email, password, confirmPassword, channelName, App.context)
        }

        binding.tvLogin.setOnClickListener {
            Toast.makeText(requireContext(), "Login screen coming soon", Toast.LENGTH_SHORT).show()
        }
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null
    }
}
'''
    
    # Write file
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, "w") as f:
        f.write(content)
    
    print(f"✓ Created: {file_path}")
    
    # Verify it was written correctly
    with open(file_path, "r") as f:
        lines = f.readlines()
        print(f"✓ File size: {len(lines)} lines")
        
        # Check for token reference
        for i, line in enumerate(lines, 1):
            if "token" in line:
                print(f"  Line {i}: {line.strip()}")
    
    return True

def check_models():
    """Check that models have correct structure"""
    print("\n" + "="*60)
    print("CHECKING MODEL STRUCTURE")
    print("="*60)
    
    models_ok = True
    
    # Check User.kt
    user_path = "app/src/main/java/com/streamflix/models/User.kt"
    if os.path.exists(user_path):
        with open(user_path, "r") as f:
            content = f.read()
            if "token" in content:
                print("❌ ERROR: User.kt contains 'token' (should not!)")
                models_ok = False
            else:
                print("✓ User.kt does not contain token (correct)")
    else:
        print("⚠ User.kt not found")
        models_ok = False
    
    # Check AuthData.kt
    authdata_path = "app/src/main/java/com/streamflix/models/AuthData.kt"
    if os.path.exists(authdata_path):
        with open(authdata_path, "r") as f:
            content = f.read()
            if "user" in content and "token" in content:
                print("✓ AuthData.kt contains user and token (correct)")
            else:
                print("❌ AuthData.kt missing user or token")
                models_ok = False
    else:
        print("⚠ AuthData.kt not found")
        models_ok = False
    
    return models_ok

def build_android():
    """Build Android app"""
    print("\n" + "="*60)
    print("BUILDING ANDROID APP")
    print("="*60)
    
    # Clean first
    print("Cleaning project...")
    stdout, stderr, code = run_command("./gradlew clean")
    
    if code != 0:
        print("⚠ Clean had issues:")
        print(stderr[-200:])
    
    # Build
    print("\nBuilding app...")
    stdout, stderr, code = run_command("./gradlew assembleDebug")
    
    if code == 0:
        print("✅ BUILD SUCCESSFUL!")
        
        # Check for APK
        apk_path = "app/build/outputs/apk/debug/app-debug.apk"
        if os.path.exists(apk_path):
            size = os.path.getsize(apk_path) / 1024 / 1024
            print(f"✅ APK created: {size:.2f} MB")
        return True
    else:
        print("❌ BUILD FAILED")
        print("\nError output:")
        print(stderr[-500:])
        return False

def test_laravel():
    """Test Laravel API"""
    print("\n" + "="*60)
    print("TESTING LARAVEL API")
    print("="*60)
    
    import requests
    import time
    
    try:
        # Test basic connection
        response = requests.get("http://localhost:8000/api/test", timeout=3)
        if response.status_code == 200:
            print("✅ Laravel API is running")
        else:
            print(f"❌ Laravel returned {response.status_code}")
            return False
        
        # Test registration
        test_email = f"test_{int(time.time())}@example.com"
        test_data = {
            "name": "Python Test User",
            "email": test_email,
            "password": "password123",
            "password_confirmation": "password123",
            "channel_name": "pytest"
        }
        
        response = requests.post(
            "http://localhost:8000/api/register",
            json=test_data,
            headers={"Content-Type": "application/json"},
            timeout=5
        )
        
        print(f"Registration test - Status: {response.status_code}")
        
        if response.status_code in [200, 201]:
            data = response.json()
            if data.get('success'):
                print("✅ Registration API working")
                print(f"  Token: {data['data']['token'][:30]}...")
                return True
            else:
                print(f"❌ API error: {data.get('message')}")
                return False
        else:
            print(f"❌ HTTP error: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Laravel")
        print("  Run: cd ~/Desktop/marine/streamflix && php artisan serve")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    print("STREAMFLIX COMPLETE FIX AND BUILD")
    print("="*60)
    
    # Change to Android project directory
    android_dir = "/home/marine/AndroidStudioProjects/StreamFlix"
    os.chdir(android_dir)
    print(f"Working in: {android_dir}")
    
    # Step 1: Fix RegisterFragment
    if not fix_register_fragment():
        print("❌ Failed to fix RegisterFragment")
        return
    
    # Step 2: Check models
    if not check_models():
        print("❌ Model structure issues")
        return
    
    # Step 3: Test Laravel
    if not test_laravel():
        print("\n⚠ Laravel API not working, but continuing build...")
    
    # Step 4: Build Android
    if build_android():
        print("\n" + "="*60)
        print("🎉 SUCCESS! EVERYTHING READY!")
        print("="*60)
        print("\nTo test registration:")
        print("1. Make sure Laravel is running:")
        print("   cd ~/Desktop/marine/streamflix && php artisan serve")
        print("\n2. Install on emulator:")
        print("   ./gradlew installDebug")
        print("\n3. Or use TestRegistrationActivity")
        print("   (Already configured in AndroidManifest.xml)")
        print("\n4. Open app and test registration!")
    else:
        print("\n❌ Build failed. Check errors above.")

if __name__ == "__main__":
    main()
