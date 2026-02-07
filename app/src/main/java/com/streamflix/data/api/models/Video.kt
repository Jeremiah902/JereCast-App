package com.streamflix.data.api.models

import com.google.gson.annotations.SerializedName

data class Video(
    val id: Int,
    val title: String,
    val slug: String,
    val description: String?,
    @SerializedName("thumbnail") val thumbnailUrl: String?,
    @SerializedName("video_path") val videoUrl: String?,
    val duration: String?,
    @SerializedName("views_count") val viewsCount: Int,
    @SerializedName("likes_count") val likesCount: Int,
    @SerializedName("is_liked") val isLiked: Boolean = false,
    @SerializedName("is_subscribed") val isSubscribed: Boolean = false,
    @SerializedName("published_at") val publishedAt: String,
    val category: Category?,
    val creator: Channel?
)

data class Channel(
    val id: Int,
    val name: String,
    @SerializedName("channel_name") val channelName: String,
    val avatar: String?,
    @SerializedName("cover_image") val coverImage: String? = null,
    val bio: String?,
    @SerializedName("role") val role: String? = null,
    @SerializedName("subscribers_count") val subscribersCount: Int = 0,
    @SerializedName("videos_count") val videosCount: Int = 0,
    @SerializedName("total_views") val totalViews: Long = 0,
    @SerializedName("is_subscribed") val isSubscribed: Boolean = false,
    @SerializedName("created_at") val createdAt: String? = null
)

data class Category(
    val id: Int,
    val name: String,
    val slug: String
)

data class ChannelVideosResponse(
    val channel: Channel,
    val videos: PaginatedResponse<Video>
)

data class ChannelSubscribersResponse(
    val channel: Channel,
    val subscribers: PaginatedResponse<Subscriber>
)

data class Subscriber(
    val id: Int,
    val name: String,
    @SerializedName("channel_name") val channelName: String,
    val avatar: String?,
    @SerializedName("subscribed_at") val subscribedAt: String
)
