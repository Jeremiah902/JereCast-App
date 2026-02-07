import os
import sys

def create_directory(path):
    """Create directory if it doesn't exist"""
    os.makedirs(path, exist_ok=True)
    print(f"✓ Created directory: {path}")

def create_file(file_path, content):
    """Create file with given content"""
    directory = os.path.dirname(file_path)
    create_directory(directory)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✓ Created file: {file_path}")

def main():
    base_dir = "app/src/main"
    
    # Create directories
    directories = [
        f"{base_dir}/java/com/streamflix",
        f"{base_dir}/java/com/streamflix/models",
        f"{base_dir}/java/com/streamflix/network",
        f"{base_dir}/java/com/streamflix/auth",
        f"{base_dir}/java/com/streamflix/utils",
        f"{base_dir}/res/layout",
    ]
    
    for directory in directories:
        create_directory(directory)
    
    # 1. Create RegisterFragment.kt
    create_file(
        f"{base_dir}/java/com/streamflix/auth/RegisterFragment.kt",
        """package com.streamflix.auth

import android.os.Bundle
import android.text.Editable
import android.text.TextWatcher
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.Toast
import androidx.fragment.app.Fragment
import androidx.lifecycle.ViewModelProvider
import com.streamflix.App
import com.streamflix.databinding.FragmentRegisterBinding
import com.streamflix.utils.Validator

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
        
        setupTextWatchers()
        setupObservers()
        setupClickListeners()
    }

    private fun setupTextWatchers() {
        val textWatcher = object : TextWatcher {
            override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) {}
            override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) {}
            override fun afterTextChanged(s: Editable?) {
                validateForm()
            }
        }

        binding.etName.addTextChangedListener(textWatcher)
        binding.etEmail.addTextChangedListener(textWatcher)
        binding.etPassword.addTextChangedListener(textWatcher)
        binding.etConfirmPassword.addTextChangedListener(textWatcher)
    }

    private fun validateForm(): Boolean {
        var isValid = true

        // Validate Name
        val name = binding.etName.text.toString().trim()
        if (name.isEmpty()) {
            binding.tilName.error = "Name is required"
            isValid = false
        } else if (name.length < 2) {
            binding.tilName.error = "Name must be at least 2 characters"
            isValid = false
        } else {
            binding.tilName.error = null
        }

        // Validate Email
        val email = binding.etEmail.text.toString().trim()
        if (email.isEmpty()) {
            binding.tilEmail.error = "Email is required"
            isValid = false
        } else if (!Validator.isValidEmail(email)) {
            binding.tilEmail.error = "Enter a valid email"
            isValid = false
        } else {
            binding.tilEmail.error = null
        }

        // Validate Password
        val password = binding.etPassword.text.toString()
        if (password.isEmpty()) {
            binding.tilPassword.error = "Password is required"
            isValid = false
        } else if (password.length < 8) {
            binding.tilPassword.error = "Password must be at least 8 characters"
            isValid = false
        } else {
            binding.tilPassword.error = null
        }

        // Validate Confirm Password
        val confirmPassword = binding.etConfirmPassword.text.toString()
        if (confirmPassword.isEmpty()) {
            binding.tilConfirmPassword.error = "Please confirm password"
            isValid = false
        } else if (password != confirmPassword) {
            binding.tilConfirmPassword.error = "Passwords do not match"
            isValid = false
        } else {
            binding.tilConfirmPassword.error = null
        }

        binding.btnRegister.isEnabled = isValid
        return isValid
    }

    private fun setupObservers() {
        viewModel.loading.observe(viewLifecycleOwner) { isLoading ->
            binding.progressBar.visibility = if (isLoading) View.VISIBLE else View.GONE
            binding.btnRegister.isEnabled = !isLoading
        }

        viewModel.authState.observe(viewLifecycleOwner) { state ->
            when (state) {
                is AuthViewModel.AuthState.Success -> {
                    Toast.makeText(requireContext(), "Registration successful!", Toast.LENGTH_SHORT).show()
                }
                
                is AuthViewModel.AuthState.Error -> {
                    Toast.makeText(requireContext(), "Error: " + state.message, Toast.LENGTH_LONG).show()
                }
                
                else -> {}
            }
        }
    }

    private fun setupClickListeners() {
        binding.btnRegister.setOnClickListener {
            if (validateForm()) {
                registerUser()
            }
        }

        binding.tvLogin.setOnClickListener {
            Toast.makeText(requireContext(), "Login screen coming soon", Toast.LENGTH_SHORT).show()
        }
    }

    private fun registerUser() {
        val name = binding.etName.text.toString().trim()
        val email = binding.etEmail.text.toString().trim()
        val password = binding.etPassword.text.toString()
        val confirmPassword = binding.etConfirmPassword.text.toString()
        val channelName = binding.etChannelName.text.toString().trim()

        viewModel.register(name, email, password, confirmPassword, channelName, App.context)
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null
    }
}
"""
    )
    
    # 2. Create MainActivity.kt
    create_file(
        f"{base_dir}/java/com/streamflix/MainActivity.kt",
        """package com.streamflix

import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import androidx.fragment.app.commit
import com.streamflix.auth.RegisterFragment

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        
        // Load RegisterFragment for testing
        if (savedInstanceState == null) {
            supportFragmentManager.commit {
                setReorderingAllowed(true)
                replace(R.id.fragment_container, RegisterFragment::class.java, null)
            }
        }
    }
}
"""
    )
    
    # 3. Create activity_main.xml
    create_file(
        f"{base_dir}/res/layout/activity_main.xml",
        """<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:id="@+id/fragment_container"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".MainActivity" />
"""
    )
    
    # 4. Update AndroidManifest.xml
    create_file(
        f"{base_dir}/AndroidManifest.xml",
        """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools">
    
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    
    <application
        android:name=".App"
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="StreamFlix"
        android:theme="@style/Theme.MaterialComponents.DayNight.NoActionBar"
        android:usesCleartextTraffic="true"
        tools:targetApi="31">
        
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:theme="@style/Theme.MaterialComponents.DayNight.NoActionBar">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
"""
    )
    
    # 5. Check and update build.gradle.kts
    gradle_file = "app/build.gradle.kts"
    if os.path.exists(gradle_file):
        with open(gradle_file, 'r') as f:
            content = f.read()
        
        # Add dependencies if not present
        required_deps = [
            'implementation("com.squareup.retrofit2:retrofit:2.9.0")',
            'implementation("com.squareup.retrofit2:converter-gson:2.9.0")',
            'implementation("com.squareup.okhttp3:logging-interceptor:4.12.0")',
            'implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.3")',
            'implementation("androidx.lifecycle:lifecycle-viewmodel-ktx:2.7.0")',
            'implementation("androidx.lifecycle:lifecycle-livedata-ktx:2.7.0")',
        ]
        
        for dep in required_deps:
            if dep not in content:
                # Find dependencies block and add
                if 'dependencies {' in content:
                    lines = content.split('\n')
                    new_lines = []
                    for line in lines:
                        new_lines.append(line)
                        if 'dependencies {' in line:
                            new_lines.append(f'    {dep}')
                    content = '\n'.join(new_lines)
        
        # Write back
        with open(gradle_file, 'w') as f:
            f.write(content)
        print(f"✓ Updated: {gradle_file}")
    else:
        print(f"✗ File not found: {gradle_file}")
    
    print("\n" + "="*50)
    print("ALL FILES CREATED SUCCESSFULLY!")
    print("="*50)
    print("\nNext steps:")
    print("1. Open Android Studio")
    print("2. Click 'Sync Project with Gradle Files'")
    print("3. Build the project")
    print("4. Run on emulator or device")
    print("\nTo test registration:")
    print("- Make sure Laravel API is running on http://localhost:8000")
    print("- For emulator, use URL: http://10.0.2.2:8000")
    print("- Fill in the registration form and click Register")

if __name__ == "__main__":
    main()
