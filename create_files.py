#!/usr/bin/env python3
import os

def create_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(content)
    print(f"Created: {path}")

# Create RegisterRequest.kt
create_file("app/src/main/java/com/streamflix/data/api/models/RegisterRequest.kt", """package com.streamflix.data.api.models

import com.google.gson.annotations.SerializedName

data class RegisterRequest(
    @SerializedName("name") val name: String,
    @SerializedName("email") val email: String,
    @SerializedName("password") val password: String,
    @SerializedName("password_confirmation") val passwordConfirmation: String,
    @SerializedName("role") val role: String,
    @SerializedName("channel_name") val channelName: String? = null,
    @SerializedName("channel_description") val channelDescription: String? = null,
    @SerializedName("agree_terms") val agreeTerms: Boolean = true
)
""")

# Create CheckChannelRequest.kt
create_file("app/src/main/java/com/streamflix/data/api/models/CheckChannelRequest.kt", """package com.streamflix.data.api.models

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
""")

# Create AuthResponse.kt
create_file("app/src/main/java/com/streamflix/data/api/models/AuthResponse.kt", """package com.streamflix.data.api.models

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
""")

# Create LoginRequest.kt
create_file("app/src/main/java/com/streamflix/data/api/models/LoginRequest.kt", """package com.streamflix.data.api.models

data class LoginRequest(
    val email: String,
    val password: String
)
""")

# Create ApiService.kt
create_file("app/src/main/java/com/streamflix/data/api/ApiService.kt", """package com.streamflix.data.api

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
""")

# Create ApiClient.kt
create_file("app/src/main/java/com/streamflix/data/api/ApiClient.kt", """package com.streamflix.data.api

import okhttp3.OkHttpClient
import okhttp3.logging.HttpLoggingInterceptor
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory
import java.util.concurrent.TimeUnit

object ApiClient {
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
""")

# Create AuthPreferences.kt
create_file("app/src/main/java/com/streamflix/data/preferences/AuthPreferences.kt", """package com.streamflix.data.preferences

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
""")

print("All files created successfully!")
