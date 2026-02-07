package com.streamflix.data.api.models

import com.google.gson.annotations.SerializedName

data class CreatorDashboardData(
    @SerializedName("total_videos")
    val totalVideos: Int,
    
    @SerializedName("total_views")
    val totalViews: Long,
    
    @SerializedName("subscribers")
    val subscribers: Int,
    
    @SerializedName("monthly_earnings")
    val monthlyEarnings: Double,
    
    @SerializedName("recent_videos")
    val recentVideos: List<Video>,
    
    @SerializedName("top_videos")
    val topVideos: List<Video>
)
