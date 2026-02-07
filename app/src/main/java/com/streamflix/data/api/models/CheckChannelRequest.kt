package com.streamflix.data.api.models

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
