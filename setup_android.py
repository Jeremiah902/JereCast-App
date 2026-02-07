#!/usr/bin/env python3

import os
import subprocess

def create_directory(path):
    """Create directory if it doesn't exist"""
    os.makedirs(path, exist_ok=True)
    print(f"Created directory: {path}")

def write_file(filepath, content):
    """Write content to a file"""
    with open(filepath, 'w') as f:
        f.write(content)
    print(f"Created file: {filepath}")

def main():
    # Base directory
    base_dir = "app/src/main/java/com/streamflix"
    
    # Create all necessary directories
    directories = [
        f"{base_dir}/data/api/models",
        f"{base_dir}/data/api",
        f"{base_dir}/data/preferences",
        f"{base_dir}/ui/auth",
        f"{base_dir}/ui/main",
    ]
    
    for directory in directories:
        create_directory(directory)
    
    # 1. RegisterRequest.kt
    register_request = '''package com.streamflix.data.api.models

import com.google.gson.annotations.SerializedName

data class RegisterRequest(
    @SerializedName("name") val name: String,
    @SerializedName("email") val email: String,
    @SerializedName("password") val password: String,
    @SerializedName("password_confirmation") val passwordConfirmation: String,
    @SerializedName("role") val role: String,
    @SerializedName("channel_name") val channelName: String? = None,
    @SerializedName("channel_description") val channelDescription: String? = None,
    @SerializedName("agree_terms") val agreeTerms: Boolean = True
)
'''
    write_file(f"{base_dir}/data/api/models/RegisterRequest.kt", register_request)
    
    # 2. CheckChannelRequest.kt
    check_channel = '''package com.streamflix.data.api.models

import com.google.gson.annotations.SerializedName

data class CheckChannelRequest(
    @SerializedName("channel_name") val channelName: String
)

data class CheckChannelResponse(
    @SerializedName("success") val success: Boolean,
    @SerializedName("data") val data: ChannelData?
)

data class ChannelData(
    @SerializedName("available") val available: Boolean,
    @SerializedName("channel_name") val channelName: String,
    @SerializedName("suggestions") val suggestions: List<String>
)
'''
    write_file(f"{base_dir}/data/api/models/CheckChannelRequest.kt", check_channel)
    
    # 3. AuthResponse.kt
    auth_response = '''package com.streamflix.data.api.models

import com.google.gson.annotations.SerializedName

data class AuthResponse(
    @SerializedName("success") val success: Boolean,
    @SerializedName("message") val message: String,
    @SerializedName("data") val data: AuthData?
)

data class AuthData(
    @SerializedName("user") val user: User,
    @SerializedName("token") val token: String,
    @SerializedName("token_type") val tokenType: String
)

data class User(
    @SerializedName("id") val id: Int,
    @SerializedName("name") val name: String,
    @SerializedName("email") val email: String,
    @SerializedName("role") val role: String,
    @SerializedName("channel_name") val channelName: String?,
    @SerializedName("channel_description") val channelDescription: String?,
    @SerializedName("created_at") val createdAt: String
)
'''
    write_file(f"{base_dir}/data/api/models/AuthResponse.kt", auth_response)
    
    # 4. LoginRequest.kt
    login_request = '''package com.streamflix.data.api.models

data class LoginRequest(
    val email: String,
    val password: String
)
'''
    write_file(f"{base_dir}/data/api/models/LoginRequest.kt", login_request)
    
    # 5. ApiService.kt
    api_service = '''package com.streamflix.data.api

import com.streamflix.data.api.models.*
import retrofit2.Response
import retrofit2.http.*

interface ApiService {
    @POST("register")
    suspend fun register(@Body request: RegisterRequest): Response<AuthResponse>
    
    @POST("login")
    suspend fun login(@Body request: LoginRequest): Response<AuthResponse>
    
    @POST("check-channel")
    suspend fun checkChannel(@Body request: CheckChannelRequest): Response<CheckChannelResponse>
}
'''
    write_file(f"{base_dir}/data/api/ApiService.kt", api_service)
    
    # 6. ApiClient.kt
    api_client = '''package com.streamflix.data.api

import okhttp3.OkHttpClient
import okhttp3.logging.HttpLoggingInterceptor
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory
import java.util.concurrent.TimeUnit

object ApiClient {
    // Use 10.0.2.2 for Android emulator to connect to localhost
    private const val BASE_URL = "http://10.0.2.2:8000/api/"
    
    private val loggingInterceptor = HttpLoggingInterceptor().apply {
        level = HttpLoggingInterceptor.Level.BODY
    }
    
    private val client = OkHttpClient.Builder()
        .addInterceptor(loggingInterceptor)
        .connectTimeout(30, TimeUnit.SECONDS)
        .readTimeout(30, TimeUnit.SECONDS)
        .writeTimeout(30, TimeUnit.SECONDS)
        .build()
    
    val retrofit: Retrofit = Retrofit.Builder()
        .baseUrl(BASE_URL)
        .client(client)
        .addConverterFactory(GsonConverterFactory.create())
        .build()
    
    val apiService: ApiService by lazy {
        retrofit.create(ApiService::class.java)
    }
}
'''
    write_file(f"{base_dir}/data/api/ApiClient.kt", api_client)
    
    # 7. AuthPreferences.kt
    auth_preferences = '''package com.streamflix.data.preferences

import android.content.Context
import android.content.SharedPreferences
import com.google.gson.Gson
import com.streamflix.data.api.models.User

class AuthPreferences(context: Context) {
    private val prefs: SharedPreferences = context.getSharedPreferences("streamflix_auth", Context.MODE_PRIVATE)
    private val gson = Gson()
    
    fun saveAuthToken(token: String) {
        prefs.edit().putString("auth_token", token).apply()
    }
    
    fun getAuthToken(): String? {
        return prefs.getString("auth_token", null)
    }
    
    fun saveUser(user: User) {
        val userJson = gson.toJson(user)
        prefs.edit().putString("user", userJson).apply()
    }
    
    fun getUser(): User? {
        val userJson = prefs.getString("user", null)
        return if (userJson != null) {
            gson.fromJson(userJson, User::class.java)
        } else {
            null
        }
    }
    
    fun clear() {
        prefs.edit().clear().apply()
    }
    
    fun isLoggedIn(): Boolean {
        return getAuthToken() != null
    }
    
    fun getUserRole(): String? {
        return getUser()?.role
    }
}
'''
    write_file(f"{base_dir}/data/preferences/AuthPreferences.kt", auth_preferences)
    
    # 8. RegisterActivity.kt
    register_activity = '''package com.streamflix.ui.auth

import android.content.Intent
import android.os.Bundle
import android.text.Editable
import android.text.TextWatcher
import android.view.View
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.isVisible
import androidx.lifecycle.lifecycleScope
import com.google.android.material.dialog.MaterialAlertDialogBuilder
import com.streamflix.data.api.ApiClient
import com.streamflix.data.api.models.RegisterRequest
import com.streamflix.data.api.models.CheckChannelRequest
import com.streamflix.data.preferences.AuthPreferences
import com.streamflix.databinding.ActivityRegisterBinding
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

class RegisterActivity : AppCompatActivity() {
    
    private lateinit var binding: ActivityRegisterBinding
    private lateinit var authPreferences: AuthPreferences
    private var channelCheckJob: Job? = null
    private var isChannelAvailable = false
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityRegisterBinding.inflate(layoutInflater)
        setContentView(binding.root)
        
        authPreferences = AuthPreferences(this)
        setupViews()
        setupClickListeners()
        setupTextWatchers()
    }
    
    private fun setupViews() {
        binding.rgRole.setOnCheckedChangeListener { _, checkedId ->
            if (checkedId == R.id.rbCreator) {
                binding.llCreatorFields.isVisible = true
                validateChannelName()
            } else {
                binding.llCreatorFields.isVisible = false
                isChannelAvailable = true
            }
        }
        
        binding.rbUser.isChecked = true
    }
    
    private fun setupClickListeners() {
        binding.btnRegister.setOnClickListener {
            if (validateInputs()) {
                registerUser()
            }
        }
        
        binding.tvLogin.setOnClickListener {
            startActivity(Intent(this, LoginActivity::class.java))
            finish()
        }
    }
    
    private fun setupTextWatchers() {
        binding.etChannelName.addTextChangedListener(object : TextWatcher {
            override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) {}
            
            override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) {
                channelCheckJob?.cancel()
                if (s.isNullOrEmpty()) {
                    isChannelAvailable = false
                    return
                }
                
                channelCheckJob = lifecycleScope.launch {
                    delay(500)
                    validateChannelName()
                }
            }
            
            override fun afterTextChanged(s: Editable?) {}
        })
    }
    
    private fun validateChannelName() {
        val channelName = binding.etChannelName.text.toString().trim()
        
        if (channelName.isEmpty()) {
            binding.etChannelName.error = "Channel name is required for creators"
            isChannelAvailable = false
            return
        }
        
        if (channelName.length < 3) {
            binding.etChannelName.error = "Channel name must be at least 3 characters"
            isChannelAvailable = false
            return
        }
        
        lifecycleScope.launch {
            try {
                val response = ApiClient.apiService.checkChannel(CheckChannelRequest(channelName))
                
                if (response.isSuccessful) {
                    val result = response.body()
                    if (result?.success == true) {
                        val data = result.data
                        isChannelAvailable = data?.available == true
                        
                        if (isChannelAvailable) {
                            binding.etChannelName.error = null
                        } else {
                            binding.etChannelName.error = "Channel name not available"
                            showChannelSuggestions(data?.suggestions ?: emptyList())
                        }
                    }
                }
            } catch (e: Exception) {
                // Network error
            }
        }
    }
    
    private fun showChannelSuggestions(suggestions: List<String>) {
        if (suggestions.isNotEmpty()) {
            MaterialAlertDialogBuilder(this)
                .setTitle("Channel Name Taken")
                .setMessage("Here are some available suggestions:")
                .setItems(suggestions.toTypedArray()) { _, which ->
                    binding.etChannelName.setText(suggestions[which])
                    binding.etChannelName.setSelection(suggestions[which].length)
                }
                .setPositiveButton("Try Another") { dialog, _ ->
                    dialog.dismiss()
                }
                .show()
        }
    }
    
    private fun validateInputs(): Boolean {
        val name = binding.etName.text.toString().trim()
        val email = binding.etEmail.text.toString().trim()
        val password = binding.etPassword.text.toString()
        val confirmPassword = binding.etConfirmPassword.text.toString()
        val isCreator = binding.rbCreator.isChecked
        val channelName = binding.etChannelName.text.toString().trim()
        val agreedTerms = binding.cbTerms.isChecked
        
        var isValid = true
        
        if (name.isEmpty()) {
            binding.etName.error = "Name is required"
            isValid = false
        }
        
        if (email.isEmpty()) {
            binding.etEmail.error = "Email is required"
            isValid = false
        } else if (!android.util.Patterns.EMAIL_ADDRESS.matcher(email).matches()) {
            binding.etEmail.error = "Enter a valid email"
            isValid = false
        }
        
        if (password.isEmpty()) {
            binding.etPassword.error = "Password is required"
            isValid = false
        } else if (password.length < 6) {
            binding.etPassword.error = "Password must be at least 6 characters"
            isValid = false
        }
        
        if (confirmPassword.isEmpty()) {
            binding.etConfirmPassword.error = "Please confirm password"
            isValid = false
        } else if (password != confirmPassword) {
            binding.etConfirmPassword.error = "Passwords don't match"
            isValid = false
        }
        
        if (isCreator && channelName.isEmpty()) {
            binding.etChannelName.error = "Channel name is required for creators"
            isValid = false
        } else if (isCreator && !isChannelAvailable) {
            binding.etChannelName.error = "Please choose an available channel name"
            isValid = false
        }
        
        if (!agreedTerms) {
            Toast.makeText(this, "You must agree to terms and conditions", Toast.LENGTH_SHORT).show()
            isValid = false
        }
        
        return isValid
    }
    
    private fun registerUser() {
        val name = binding.etName.text.toString().trim()
        val email = binding.etEmail.text.toString().trim()
        val password = binding.etPassword.text.toString()
        val confirmPassword = binding.etConfirmPassword.text.toString()
        val role = if (binding.rbCreator.isChecked) "creator" else "user"
        val channelName = binding.etChannelName.text.toString().trim().takeIf { it.isNotEmpty() }
        val channelDescription = binding.etChannelDescription.text.toString().trim().takeIf { it.isNotEmpty() }
        
        val registerRequest = RegisterRequest(
            name = name,
            email = email,
            password = password,
            passwordConfirmation = confirmPassword,
            role = role,
            channelName = channelName,
            channelDescription = channelDescription
        )
        
        binding.progressBar.visibility = View.VISIBLE
        binding.btnRegister.isEnabled = false
        
        lifecycleScope.launch {
            try {
                val response = ApiClient.apiService.register(registerRequest)
                
                if (response.isSuccessful) {
                    val authResponse = response.body()
                    if (authResponse?.success == true) {
                        val userData = authResponse.data
                        userData?.let {
                            authPreferences.saveAuthToken(it.token)
                            authPreferences.saveUser(it.user)
                            
                            Toast.makeText(
                                this@RegisterActivity,
                                "Registration successful!",
                                Toast.LENGTH_SHORT
                            ).show()
                            
                            navigateToMainActivity(it.user.role)
                        }
                    } else {
                        Toast.makeText(
                            this@RegisterActivity,
                            authResponse?.message ?: "Registration failed",
                            Toast.LENGTH_LONG
                        ).show()
                    }
                } else {
                    Toast.makeText(
                        this@RegisterActivity,
                        "Registration failed",
                        Toast.LENGTH_LONG
                    ).show()
                }
            } catch (e: Exception) {
                Toast.makeText(
                    this@RegisterActivity,
                    "Network error: ${e.message}",
                    Toast.LENGTH_LONG
                ).show()
            } finally {
                binding.progressBar.visibility = View.GONE
                binding.btnRegister.isEnabled = true
            }
        }
    }
    
    private fun navigateToMainActivity(role: String) {
        val intent = Intent(this, MainActivity::class.java)
        intent.putExtra("role", role)
        startActivity(intent)
        finish()
    }
}
'''
    write_file(f"{base_dir}/ui/auth/RegisterActivity.kt", register_activity)
    
    print("\n" + "="*50)
    print("ALL FILES CREATED SUCCESSFULLY!")
    print("="*50)
    print("\nNext steps:")
    print("1. Update your build.gradle with Retrofit dependencies")
    print("2. Create the layout XML files")
    print("3. Update AndroidManifest.xml with permissions")
    print("4. Sync and build your project")

if __name__ == "__main__":
    main()
