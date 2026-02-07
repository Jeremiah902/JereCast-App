package com.streamflix.ui.auth

import android.content.Intent
import android.os.Bundle
import android.view.View
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.lifecycleScope
import com.streamflix.MainActivity
import com.streamflix.data.api.ApiClient
import com.streamflix.data.api.models.LoginRequest
import com.streamflix.databinding.ActivityLoginBinding
import com.streamflix.utils.Prefs
import kotlinx.coroutines.launch

class LoginActivity : AppCompatActivity() {
    
    private lateinit var binding: ActivityLoginBinding
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityLoginBinding.inflate(layoutInflater)
        setContentView(binding.root)
        
        if (Prefs.isLoggedIn(this)) {
            navigateToMainActivity(Prefs.getUser(this)?.role, true)
        }
        
        setupClickListeners()
    }
    
    private fun setupClickListeners() {
        binding.btnLogin.setOnClickListener {
            if (validateInputs()) {
                loginUser()
            }
        }
        
        binding.tvRegister.setOnClickListener {
            startActivity(Intent(this, RegisterActivity::class.java))
        }
    }
    
    private fun validateInputs(): Boolean {
        val email = binding.etEmail.text.toString().trim()
        val password = binding.etPassword.text.toString()
        
        var isValid = true
        
        if (email.isEmpty()) {
            binding.etEmail.error = "Email is required"
            isValid = false
        }
        
        if (password.isEmpty()) {
            binding.etPassword.error = "Password is required"
            isValid = false
        }
        
        return isValid
    }
    
    private fun loginUser() {
        val email = binding.etEmail.text.toString().trim()
        val password = binding.etPassword.text.toString()
        
        val loginRequest = LoginRequest(email, password)
        
        binding.progressBar.visibility = View.VISIBLE
        binding.btnLogin.isEnabled = false
        
        lifecycleScope.launch {
            try {
                val apiService = ApiClient.getApiService(this@LoginActivity)
                val response = apiService.login(loginRequest)
                
                if (response.isSuccessful) {
                    val authResponse = response.body()
                    if (authResponse?.success == true) {
                        val userData = authResponse.data
                        userData?.let {
                            Prefs.saveToken(this@LoginActivity, it.token)
                            Prefs.saveUser(this@LoginActivity, it.user)
                            
                            navigateToMainActivity(it.user.role, false)
                        }
                    } else {
                        Toast.makeText(
                            this@LoginActivity,
                            authResponse?.message ?: "Login failed",
                            Toast.LENGTH_LONG
                        ).show()
                    }
                } else {
                    Toast.makeText(
                        this@LoginActivity,
                        "Invalid credentials",
                        Toast.LENGTH_LONG
                    ).show()
                }
            } catch (e: Exception) {
                Toast.makeText(
                    this@LoginActivity,
                    "Network error: ${e.message}",
                    Toast.LENGTH_LONG
                ).show()
            } finally {
                binding.progressBar.visibility = View.GONE
                binding.btnLogin.isEnabled = true
            }
        }
    }
    
    private fun navigateToMainActivity(role: String?, finishActivity: Boolean) {
        val intent = Intent(this, MainActivity::class.java)
        intent.putExtra("role", role ?: "user")
        startActivity(intent)
        if (finishActivity) {
            finish()
        }
    }
}
