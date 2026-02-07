import os

# Define the base directory
BASE_DIR = "app/src/main/java/com/streamflix"

# Create directories
directories = [
    "models",
    "network",
    "auth",
    "utils"
]

for directory in directories:
    os.makedirs(os.path.join(BASE_DIR, directory), exist_ok=True)

# Define all files with their content
files = {
    # Models
    "models/RegisterRequest.kt": """package com.streamflix.models

import com.google.gson.annotations.SerializedName

data class RegisterRequest(
    @SerializedName("name") val name: String,
    @SerializedName("email") val email: String,
    @SerializedName("password") val password: String,
    @SerializedName("password_confirmation") val passwordConfirmation: String,
    @SerializedName("channel_name") val channelName: String? = null
)""",

    "models/ApiResponse.kt": """package com.streamflix.models

import com.google.gson.annotations.SerializedName

data class ApiResponse<T>(
    @SerializedName("success") val success: Boolean,
    @SerializedName("message") val message: String,
    @SerializedName("data") val data: T? = null,
    @SerializedName("errors") val errors: Map<String, List<String>>? = null
)""",

    "models/AuthData.kt": """package com.streamflix.models

import com.google.gson.annotations.SerializedName

data class AuthData(
    @SerializedName("user") val user: User,
    @SerializedName("token") val token: String,
    @SerializedName("token_type") val tokenType: String
)""",

    "models/User.kt": """package com.streamflix.models

import com.google.gson.annotations.SerializedName

data class User(
    @SerializedName("id") val id: Int,
    @SerializedName("name") val name: String,
    @SerializedName("email") val email: String,
    @SerializedName("channel_name") val channelName: String?,
    @SerializedName("role") val role: String,
    @SerializedName("status") val status: String,
    @SerializedName("last_login_at") val lastLoginAt: String?,
    @SerializedName("created_at") val createdAt: String,
    @SerializedName("updated_at") val updatedAt: String
)""",

    "models/LoginRequest.kt": """package com.streamflix.models

import com.google.gson.annotations.SerializedName

data class LoginRequest(
    @SerializedName("email") val email: String,
    @SerializedName("password") val password: String
)""",

    # Network
    "network/ApiService.kt": """package com.streamflix.network

import com.streamflix.models.*
import retrofit2.Response
import retrofit2.http.Body
import retrofit2.http.POST

interface ApiService {
    @POST("api/v1/register")
    suspend fun register(@Body request: RegisterRequest): Response<ApiResponse<AuthData>>
    
    @POST("api/v1/login")
    suspend fun login(@Body request: LoginRequest): Response<ApiResponse<AuthData>>
}""",

    "network/ApiClient.kt": """package com.streamflix.network

import okhttp3.OkHttpClient
import okhttp3.logging.HttpLoggingInterceptor
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory
import java.util.concurrent.TimeUnit

object ApiClient {
    private const val BASE_URL = "http://10.0.2.2:8000/"
    
    private val loggingInterceptor = HttpLoggingInterceptor().apply {
        level = HttpLoggingInterceptor.Level.BODY
    }
    
    private val client = OkHttpClient.Builder()
        .addInterceptor(loggingInterceptor)
        .connectTimeout(30, TimeUnit.SECONDS)
        .readTimeout(30, TimeUnit.SECONDS)
        .writeTimeout(30, TimeUnit.SECONDS)
        .build()
    
    private val retrofit = Retrofit.Builder()
        .baseUrl(BASE_URL)
        .client(client)
        .addConverterFactory(GsonConverterFactory.create())
        .build()
    
    val apiService: ApiService = retrofit.create(ApiService::class.java)
}""",

    # Utils
    "utils/Prefs.kt": """package com.streamflix.utils

import android.content.Context
import android.content.SharedPreferences
import com.google.gson.Gson
import com.streamflix.models.User

object Prefs {
    private const val PREFS_NAME = "streamflix_prefs"
    private const val KEY_TOKEN = "auth_token"
    private const val KEY_USER = "user_data"
    
    private fun getPrefs(context: Context): SharedPreferences {
        return context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
    }
    
    fun saveToken(context: Context, token: String) {
        getPrefs(context).edit().putString(KEY_TOKEN, token).apply()
    }
    
    fun getToken(context: Context): String {
        return getPrefs(context).getString(KEY_TOKEN, "") ?: ""
    }
    
    fun saveUser(context: Context, user: User) {
        val json = Gson().toJson(user)
        getPrefs(context).edit().putString(KEY_USER, json).apply()
    }
    
    fun getUser(context: Context): User? {
        val json = getPrefs(context).getString(KEY_USER, null)
        return if (json != null) Gson().fromJson(json, User::class.java) else null
    }
    
    fun clear(context: Context) {
        getPrefs(context).edit().clear().apply()
    }
    
    fun isLoggedIn(context: Context): Boolean {
        return getToken(context).isNotEmpty()
    }
}""",

    "utils/Validator.kt": """package com.streamflix.utils

import java.util.regex.Pattern

object Validator {
    
    private const val EMAIL_PATTERN = "^[A-Za-z0-9+_.-]+@[A-Za-z0-9.-]+$"
    
    fun isValidEmail(email: String): Boolean {
        return Pattern.compile(EMAIL_PATTERN).matcher(email).matches()
    }
    
    fun isValidPassword(password: String): Boolean {
        return password.length >= 8
    }
}""",

    # Auth
    "auth/AuthViewModel.kt": """package com.streamflix.auth

import android.content.Context
import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.streamflix.models.*
import com.streamflix.network.ApiClient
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
                    channelName = channelName?.ifEmpty { null }
                )

                val response = ApiClient.apiService.register(request)
                
                if (response.isSuccessful) {
                    val apiResponse = response.body()
                    if (apiResponse?.success == true && apiResponse.data != null) {
                        Prefs.saveToken(context, apiResponse.data.token)
                        Prefs.saveUser(context, apiResponse.data.user)
                        _authState.value = AuthState.Success(apiResponse.data.user)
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
                val response = ApiClient.apiService.login(request)
                
                if (response.isSuccessful) {
                    val apiResponse = response.body()
                    if (apiResponse?.success == true && apiResponse.data != null) {
                        Prefs.saveToken(context, apiResponse.data.token)
                        Prefs.saveUser(context, apiResponse.data.user)
                        _authState.value = AuthState.Success(apiResponse.data.user)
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

    sealed class AuthState {
        data class Success(val user: User) : AuthState()
        data class Error(val message: String) : AuthState()
        object LoggedOut : AuthState()
    }
}""",

    # App Class
    "App.kt": """package com.streamflix

import android.app.Application
import android.content.Context

class App : Application() {
    
    companion object {
        lateinit var context: Context
            private set
    }

    override fun onCreate() {
        super.onCreate()
        context = applicationContext
    }
}"""
}

# Create layout directory
os.makedirs("app/src/main/res/layout", exist_ok=True)

# Create layout file
layout__file = "app/src/main/res/layout/fragment_register.xml"
layout_content = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:padding="16dp"
    android:background="@android:color/white">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:gravity="center">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Create Account"
            android:textSize="28sp"
            android:textStyle="bold"
            android:layout_marginTop="40dp"
            android:layout_marginBottom="30dp"
            android:textColor="@android:color/black" />

        <com.google.android.material.textfield.TextInputLayout
            android:id="@+id/tilName"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="12dp"
            style="@style/Widget.MaterialComponents.TextInputLayout.OutlinedBox">

            <com.google.android.material.textfield.TextInputEditText
                android:id="@+id/etName"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:hint="Full Name"
                android:inputType="textCapWords" />
        </com.google.android.material.textfield.TextInputLayout>

        <com.google.android.material.textfield.TextInputLayout
            android:id="@+id/tilEmail"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="12dp"
            style="@style/Widget.MaterialComponents.TextInputLayout.OutlinedBox">

            <com.google.android.material.textfield.TextInputEditText
                android:id="@+id/etEmail"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:hint="Email"
                android:inputType="textEmailAddress" />
        </com.google.android.material.textfield.TextInputLayout>

        <com.google.android.material.textfield.TextInputLayout
            android:id="@+id/tilChannelName"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="12dp"
            style="@style/Widget.MaterialComponents.TextInputLayout.OutlinedBox">

            <com.google.android.material.textfield.TextInputEditText
                android:id="@+id/etChannelName"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:hint="Channel Name (Optional)" />
        </com.google.android.material.textfield.TextInputLayout>

        <com.google.android.material.textfield.TextInputLayout
            android:id="@+id/tilPassword"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="12dp"
            style="@style/Widget.MaterialComponents.TextInputLayout.OutlinedBox"
            app:passwordToggleEnabled="true">

            <com.google.android.material.textfield.TextInputEditText
                android:id="@+id/etPassword"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:hint="Password"
                android:inputType="textPassword" />
        </com.google.android.material.textfield.TextInputLayout>

        <com.google.android.material.textfield.TextInputLayout
            android:id="@+id/tilConfirmPassword"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="24dp"
            style="@style/Widget.MaterialComponents.TextInputLayout.OutlinedBox"
            app:passwordToggleEnabled="true">

            <com.google.android.material.textfield.TextInputEditText
                android:id="@+id/etConfirmPassword"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:hint="Confirm Password"
                android:inputType="textPassword" />
        </com.google.android.material.textfield.TextInputLayout>

        <ProgressBar
            android:id="@+id/progressBar"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginBottom="16dp"
            android:visibility="gone" />

        <com.google.android.material.button.MaterialButton
            android:id="@+id/btnRegister"
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:text="Register"
            android:textSize="18sp"
            android:layout_marginBottom="16dp"
            app:cornerRadius="12dp"
            android:backgroundTint="@android:color/holo_red_dark" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Already have an account?"
            android:layout_marginTop="20dp"
            android:textColor="@android:color/black" />

        <TextView
            android:id="@+id/tvLogin"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Login here"
            android:textStyle="bold"
            android:padding="8dp"
            android:clickable="true"
            android:focusable="true"
            android:textColor="@android:color/holo_red_dark" />

    </LinearLayout>
</ScrollView>"""

# Create all files
print("Creating files...")
for file_path, content in files.items():
    full_path = os.path.join(BASE_DIR, file_path)
    with open(full_path, "w") as f:
        f.write(content)
    print(f"Created: {full_path}")

# Create layout file
with open(layout_file, "w") as f:
    f.write(layout_content)
print(f"Created: {layout_file}")

print("\nAll files created successfully!")
print("\nNext steps:")
print("1. Add dependencies to build.gradle.kts")
print("2. Update AndroidManifest.xml")
print("3. Create RegisterFragment.kt")
