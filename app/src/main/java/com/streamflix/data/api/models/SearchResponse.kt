package com.streamflix.data.api.models

import com.google.gson.annotations.SerializedName

data class SearchResponse(
    @SerializedName("videos") val videos: List<Video>,
    @SerializedName("channels") val channels: List<Channel>
)
