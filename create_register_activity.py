import os

def create_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(content)
    print(f"Created: {path}")

create_file("app/src/main/java/com/streamflix/ui/auth/RegisterActivity.kt", """package com.streamflix.ui.auth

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
""")

print("RegisterActivity.kt created!")
