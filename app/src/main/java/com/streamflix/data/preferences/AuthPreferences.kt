package com.streamflix.data.preferences

import android.content.Context
import android.content.SharedPreferences
import com.google.gson.Gson
import com.streamflix.data.api.models.User
import com.streamflix.utils.Prefs

class AuthPreferences(private val context: Context) {

    private val sharedPreferences: SharedPreferences =
        context.getSharedPreferences("auth_prefs", Context.MODE_PRIVATE)

    fun getAuthToken(): String? {
        return sharedPreferences.getString("auth_token", null)
    }

    fun saveAuthToken(token: String) {
        sharedPreferences.edit().putString("auth_token", token).apply()
    }

    fun saveUser(user: User) {
        val userJson = Gson().toJson(user)
        sharedPreferences.edit().putString("user_details", userJson).apply()
    }

    fun getUser(): User? {
        val userJson = sharedPreferences.getString("user_details", null)
        return if (userJson != null) {
            Gson().fromJson(userJson, User::class.java)
        } else {
            null
        }
    }
    
    fun clear() {
        sharedPreferences.edit().clear().commit()
        Prefs.clear(context)
    }
}
