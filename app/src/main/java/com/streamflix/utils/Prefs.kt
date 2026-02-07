package com.streamflix.utils

import android.content.Context
import android.content.SharedPreferences
import com.google.gson.Gson
import com.streamflix.data.api.models.User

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
        getPrefs(context).edit().clear().commit()
    }
    
    fun isLoggedIn(context: Context): Boolean {
        val token = getToken(context)
        val user = getUser(context)
        return token.isNotEmpty() && user != null
    }
}
