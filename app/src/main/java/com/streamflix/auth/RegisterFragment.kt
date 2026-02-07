package com.streamflix.auth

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
                    val message = "✓ Registration successful!\nUser: ${state.authData.user.name}\nEmail: ${state.authData.user.email}\nToken: ${state.authData.token.take(20)}..."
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
