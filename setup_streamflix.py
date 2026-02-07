#!/usr/bin/env python3
import os

print("Creating StreamFlix Android project structure...")

# Create directory structure
directories = [
    "app/src/main/java/com/streamflix/android/data/models",
    "app/src/main/java/com/streamflix/android/data/api",
    "app/src/main/java/com/streamflix/android/data/repository",
    "app/src/main/java/com/streamflix/android/utils"
]

for directory in directories:
    os.makedirs(directory, exist_ok=True)
    print(f"Created directory: {directory}")

# 1. Create User.kt
user_content = '''package com.streamflix.android.data.models

import com.google.gson.annotations.SerializedName

data class User(
    @SerializedName("id")
    val id: Int,
    
    @SerializedName("name")
    val name: String,
    
    @SerializedName("email")
    val email: String,
    
    @SerializedName("role")
    val role: String? = null,
    
    @SerializedName("email_verified_at")
    val emailVerifiedAt: String? = null,
    
    @SerializedName("created_at")
    val createdAt: String? = null,
    
    @SerializedName("updated_at")
    val updatedAt: String? = null
)'''

with open("app/src/main/java/com/streamflix/android/data/models/User.kt", "w") as f:
    f.write(user_content)
print("Created: User.kt")

# 2. Create Video.kt
video_content = '''package com.streamflix.android.data.models

import com.google.gson.annotations.SerializedName

data class Video(
    @SerializedName("id")
    val id: Int,
    
    @SerializedName("title")
    val title: String,
    
    @SerializedName("description")
    val description: String? = null,
    
    @SerializedName("video_url")
    val videoUrl: String,
    
    @SerializedName("thumbnail_url")
    val thumbnailUrl: String? = null,
    
    @SerializedName("duration")
    val duration: Int = 0,
    
    @SerializedName("views")
    val views: Int = 0,
    
    @SerializedName("likes_count")
    val likesCount: Int = 0,
    
    @SerializedName("is_liked")
    val isLiked: Boolean = false,
    
    @SerializedName("category")
    val category: String? = null,
    
    @SerializedName("user_id")
    val userId: Int,
    
    @SerializedName("created_at")
    val createdAt: String? = null
)'''

with open("app/src/main/java/com/streamflix/android/data/models/Video.kt", "w") as f:
    f.write(video_content)
print("Created: Video.kt")

# 3. Create ApiResponse.kt
api_response_content = '''package com.streamflix.android.data.models

import com.google.gson.annotations.SerializedName

data class ApiResponse(
    @SerializedName("success")
    val success: Boolean,
    
    @SerializedName("message")
    val message: String? = null,
    
    @SerializedName("data")
    val data: Any? = null
)'''

with open("app/src/main/java/com/streamflix/android/data/models/ApiResponse.kt", "w") as f:
    f.write(api_response_content)
print("Created: ApiResponse.kt")

# 4. Create AuthManager.kt
auth_manager_content = '''package com.streamflix.android.utils

import android.content.Context
import android.content.SharedPreferences

class AuthManager(private val context: Context) {
    
    private val prefs: SharedPreferences = context.getSharedPreferences(
        "streamflix_auth",
        Context.MODE_PRIVATE
    )
    
    companion object {
        private const val KEY_TOKEN = "auth_token"
        private const val KEY_USER_ID = "user_id"
        private const val KEY_USER_NAME = "user_name"
        private const val KEY_USER_EMAIL = "user_email"
        private const val KEY_USER_ROLE = "user_role"
    }
    
    fun saveAuthToken(token: String) {
        prefs.edit().putString(KEY_TOKEN, token).apply()
    }
    
    fun getAuthToken(): String? = prefs.getString(KEY_TOKEN, null)
    
    fun getBearerToken(): String {
        val token = getAuthToken()
        return if (token != null && token.isNotEmpty()) "Bearer $token" else ""
    }
    
    fun saveUserData(id: Int, name: String, email: String, role: String?) {
        prefs.edit().apply {
            putInt(KEY_USER_ID, id)
            putString(KEY_USER_NAME, name)
            putString(KEY_USER_EMAIL, email)
            if (role != null) {
                putString(KEY_USER_ROLE, role)
            }
            apply()
        }
    }
    
    fun isLoggedIn(): Boolean {
        val token = getAuthToken()
        return token != null && token.isNotEmpty()
    }
    
    fun getUserId(): Int = prefs.getInt(KEY_USER_ID, -1)
    
    fun getUserName(): String = prefs.getString(KEY_USER_NAME, "") ?: ""
    
    fun getUserEmail(): String = prefs.getString(KEY_USER_EMAIL, "") ?: ""
    
    fun getUserRole(): String? = prefs.getString(KEY_USER_ROLE, null)
    
    fun clearAuthData() {
        prefs.edit().clear().apply()
    }
}'''

with open("app/src/main/java/com/streamflix/android/utils/AuthManager.kt", "w") as f:
    f.write(auth_manager_content)
print("Created: AuthManager.kt")

# 5. Create ApiClient.kt
api_client_content = '''package com.streamflix.android.data.api

import okhttp3.OkHttpClient
import okhttp3.logging.HttpLoggingInterceptor
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory
import java.util.concurrent.TimeUnit

object ApiClient {
    // For Android emulator
    private const val BASE_URL = "http://10.0.2.2:8000/"
    
    private val client = OkHttpClient.Builder()
        .connectTimeout(30, TimeUnit.SECONDS)
        .readTimeout(30, TimeUnit.SECONDS)
        .writeTimeout(30, TimeUnit.SECONDS)
        .addInterceptor(HttpLoggingInterceptor().apply {
            level = HttpLoggingInterceptor.Level.BODY
        })
        .build()
    
    private val retrofit = Retrofit.Builder()
        .baseUrl(BASE_URL)
        .client(client)
        .addConverterFactory(GsonConverterFactory.create())
        .build()
    
    fun <T> createService(serviceClass: Class<T>): T {
        return retrofit.create(serviceClass)
    }
}'''

with open("app/src/main/java/com/streamflix/android/data/api/ApiClient.kt", "w") as f:
    f.write(api_client_content)
print("Created: ApiClient.kt")

print("\n" + "="*60)
print("BASIC FILES CREATED SUCCESSFULLY!")
print("="*60)
print("\nCreated these essential files:")
print("1. User.kt, Video.kt, ApiResponse.kt - Data models")
print("2. AuthManager.kt - Authentication utility")
print("3. ApiClient.kt - Retrofit HTTP client")
print("\nNext, create your API service interfaces.")
