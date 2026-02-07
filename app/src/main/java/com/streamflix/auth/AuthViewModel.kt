package com.streamflix.auth

import android.content.Context
import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.streamflix.data.api.ApiClient
import com.streamflix.data.api.models.AuthData
import com.streamflix.data.api.models.LoginRequest
import com.streamflix.data.api.models.RegisterRequest
import com.streamflix.utils.Prefs
import kotlinx.coroutines.launch

class AuthViewModel : ViewModel() {
    
    private val _authState = MutableLiveData<AuthState>()
    val authState: LiveData<AuthState> = _authState
    
    private val _loading = MutableLiveData<Boolean>()
    val loading: LiveData<Boolean> = _loading

    fun register(
        name: String, 
        email: String, 
        password: String, 
        confirmPassword: String, 
        channelName: String? = null,
        context: Context
    ) {
        viewModelScope.launch {
            _loading.value = true
            try {
                val request = RegisterRequest(
                    name = name,
                    email = email,
                    password = password,
                    passwordConfirmation = confirmPassword,
                    role = "user", // Or determine the role based on your logic
                    channelName = channelName?.ifEmpty { null }
                )

                val response = ApiClient.getApiService(context).register(request)
                
                if (response.isSuccessful) {
                    val apiResponse = response.body()
                    if (apiResponse?.success == true && apiResponse.data != null) {
                        Prefs.saveToken(context, apiResponse.data.token)
                        Prefs.saveUser(context, apiResponse.data.user)
                        _authState.value = AuthState.Success(apiResponse.data)
                    } else {
                        val errorMessage = apiResponse?.message ?: "Registration failed"
                        _authState.value = AuthState.Error(errorMessage)
                    }
                } else {
                    val errorMessage = try {
                        val errorBody = response.errorBody()?.string()
                        errorBody ?: "Registration failed"
                    } catch (e: Exception) {
                        "Registration failed: ${response.code()}"
                    }
                    _authState.value = AuthState.Error(errorMessage)
                }
            } catch (e: Exception) {
                _authState.value = AuthState.Error("Network error: ${e.message}")
            } finally {
                _loading.value = false
            }
        }
    }

    fun login(email: String, password: String, context: Context) {
        viewModelScope.launch {
            _loading.value = true
            try {
                val request = LoginRequest(email, password)
                val response = ApiClient.getApiService(context).login(request)
                
                if (response.isSuccessful) {
                    val apiResponse = response.body()
                    if (apiResponse?.success == true && apiResponse.data != null) {
                        Prefs.saveToken(context, apiResponse.data.token)
                        Prefs.saveUser(context, apiResponse.data.user)
                        _authState.value = AuthState.Success(apiResponse.data)
                    } else {
                        _authState.value = AuthState.Error(
                            apiResponse?.message ?: "Login failed"
                        )
                    }
                } else {
                    _authState.value = AuthState.Error("Invalid credentials")
                }
            } catch (e: Exception) {
                _authState.value = AuthState.Error("Network error: ${e.message}")
            } finally {
                _loading.value = false
            }
        }
    }

    fun logout(context: Context) {
        Prefs.clear(context)
        _authState.value = AuthState.LoggedOut
    }

    sealed class AuthState {
        data class Success(val authData: AuthData) : AuthState()
        data class Error(val message: String) : AuthState()
        object LoggedOut : AuthState()
    }
}