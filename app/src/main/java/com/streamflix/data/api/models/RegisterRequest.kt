package com.streamflix.data.api.models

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
