package com.streamflix.data.api.models

import com.google.gson.annotations.SerializedName

data class AdminDashboardData(
    @SerializedName("users") val users: UserStats,
    @SerializedName("videos") val videos: VideoStats,
    @SerializedName("categories") val categoriesCount: Int,
    @SerializedName("recent_users") val recentUsers: List<User>,
    @SerializedName("recent_videos") val recentVideos: List<Video>
)

data class UserStats(
    @SerializedName("total") val total: Int,
    @SerializedName("admins") val admins: Int,
    @SerializedName("creators") val creators: Int,
    @SerializedName("users") val users: Int
)

data class VideoStats(
    @SerializedName("total") val total: Int,
    @SerializedName("pending") val pending: Int,
    @SerializedName("approved") val approved: Int,
    @SerializedName("rejected") val rejected: Int
)
