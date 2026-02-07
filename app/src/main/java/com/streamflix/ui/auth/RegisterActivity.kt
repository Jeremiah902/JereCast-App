package com.streamflix.ui.auth

import android.content.Intent
import android.os.Bundle
import android.util.Log
import android.view.View
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.isVisible
import androidx.lifecycle.lifecycleScope
import com.streamflix.MainActivity
import com.streamflix.R
import com.streamflix.data.api.ApiClient
import com.streamflix.data.api.models.RegisterRequest
import com.streamflix.databinding.ActivityRegisterBinding
import com.streamflix.utils.Prefs
import kotlinx.coroutines.launch
import org.json.JSONObject

class RegisterActivity : AppCompatActivity() {
    
    private lateinit var binding: ActivityRegisterBinding
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityRegisterBinding.inflate(layoutInflater)
        setContentView(binding.root)
        
        setupViews()
        setupClickListeners()
    }
    
    private fun setupViews() {
        binding.rgRole.setOnCheckedChangeListener { _, checkedId ->
            binding.llCreatorFields.isVisible = (checkedId == R.id.rbCreator)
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
        }
    }
    
    private fun validateInputs(): Boolean {
        val name = binding.etName.text.toString().trim()
        val email = binding.etEmail.text.toString().trim()
        val password = binding.etPassword.text.toString()
        val confirmPassword = binding.etConfirmPassword.text.toString()
        val isCreator = binding.rbCreator.isChecked
        val channelName = binding.etChannelName.text.toString().trim()
        
        var isValid = true
        
        if (name.isEmpty()) {
            binding.etName.error = "Name is required"
            isValid = false
        }
        
        if (email.isEmpty()) {
            binding.etEmail.error = "Email is required"
            isValid = false
        }
        
        if (password.isEmpty()) {
            binding.etPassword.error = "Password is required"
            isValid = false
        }
        
        if (password != confirmPassword) {
            binding.etConfirmPassword.error = "Passwords don't match"
            isValid = false
        }
        
        if (isCreator && channelName.isEmpty()) {
            binding.etChannelName.error = "Channel name is required"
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
        val channelName = binding.etChannelName.text.toString().trim()
        val channelDescription = binding.etChannelDescription.text.toString().trim()
        
        val registerRequest = RegisterRequest(
            name = name,
            email = email,
            password = password,
            passwordConfirmation = confirmPassword,
            role = role,
            channelName = if (channelName.isEmpty()) null else channelName,
            channelDescription = if (channelDescription.isEmpty()) null else channelDescription,
            agreeTerms = true
        )
        
        binding.progressBar.visibility = View.VISIBLE
        binding.btnRegister.isEnabled = false
        
        lifecycleScope.launch {
            try {
                val apiService = ApiClient.getApiService(this@RegisterActivity)
                val response = apiService.register(registerRequest)
                
                if (response.isSuccessful) {
                    val authResponse = response.body()
                    if (authResponse?.success == true) {
                        val userData = authResponse.data
                        userData?.let {
                            Prefs.saveToken(this@RegisterActivity, it.token)
                            Prefs.saveUser(this@RegisterActivity, it.user)
                            navigateToMainActivity(it.user.role)
                        }
                    } else {
                        Toast.makeText(this@RegisterActivity, authResponse?.message ?: "Registration failed", Toast.LENGTH_LONG).show()
                    }
                } else {
                    val errorBody = response.errorBody()?.string()
                    Log.e("RegisterActivity", "ERROR: $errorBody")
                    val errorMessage = try {
                        val jsonError = JSONObject(errorBody)
                        jsonError.optString("message", "Registration failed")
                    } catch (e: Exception) {
                        "Registration failed: ${response.code()}"
                    }
                    Toast.makeText(this@RegisterActivity, errorMessage, Toast.LENGTH_LONG).show()
                }
            } catch (e: Exception) {
                Log.e("RegisterActivity", "Network error", e)
                Toast.makeText(this@RegisterActivity, "Error: ${e.message}", Toast.LENGTH_LONG).show()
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
    }
}
