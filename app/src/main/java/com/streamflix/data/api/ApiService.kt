package com.streamflix.data.api

import com.streamflix.data.api.models.*
import retrofit2.Response
import retrofit2.http.*

interface ApiService {
    // Authentication
    @POST("register")
    suspend fun register(@Body request: RegisterRequest): Response<AuthResponse>
    
    @POST("login")
    suspend fun login(@Body request: LoginRequest): Response<AuthResponse>
    
    @POST("check-channel")
    suspend fun checkChannel(@Body request: CheckChannelRequest): Response<CheckChannelResponse>

    @POST("logout")
    suspend fun logout(): Response<ApiResponse<Unit>>

    @GET("user")
    suspend fun getCurrentUser(): Response<ApiResponse<User>>

    // Admin Endpoints
    @GET("admin/dashboard")
    suspend fun getAdminDashboard(): Response<ApiResponse<AdminDashboardData>>

    @GET("admin/users")
    suspend fun getAdminUsers(
        @Query("page") page: Int? = null,
        @Query("search") search: String? = null,
        @Query("role") role: String? = null,
        @Query("per_page") perPage: Int? = null
    ): Response<ApiResponse<PaginatedResponse<User>>>

    @DELETE("admin/users/{id}")
    suspend fun deleteUser(@Path("id") id: Int): Response<ApiResponse<Unit>>

    @PUT("admin/users/{id}")
    suspend fun updateUser(
        @Path("id") id: Int,
        @Body user: Map<String, String>
    ): Response<ApiResponse<User>>

    @GET("admin/videos")
    suspend fun getAdminVideos(
        @Query("page") page: Int? = null,
        @Query("status") status: String? = null,
        @Query("search") search: String? = null,
        @Query("per_page") perPage: Int? = null
    ): Response<ApiResponse<PaginatedResponse<Video>>>

    @POST("admin/videos/{id}/approve")
    suspend fun approveVideo(@Path("id") id: Int): Response<ApiResponse<Video>>

    @POST("admin/videos/{id}/reject")
    suspend fun rejectVideo(
        @Path("id") id: Int,
        @Body reason: Map<String, String>
    ): Response<ApiResponse<Video>>

    // Creator Endpoints
    @GET("creator/dashboard")
    suspend fun getCreatorDashboard(): Response<ApiResponse<CreatorDashboardData>>

    // Channels
    @GET("channels/{id}")
    suspend fun getChannelDetails(@Path("id") id: Int): Response<ApiResponse<Channel>>

    // Videos
    @GET("videos/trending")
    suspend fun getTrendingVideos(
        @Query("page") page: Int? = null,
        @Query("per_page") perPage: Int? = null
    ): Response<ApiResponse<PaginatedResponse<Video>>>

    @GET("videos/popular")
    suspend fun getPopularVideos(
        @Query("page") page: Int? = null,
        @Query("per_page") perPage: Int? = null
    ): Response<ApiResponse<PaginatedResponse<Video>>>

    @GET("videos/{id}")
    suspend fun getVideoDetails(@Path("id") id: Int): Response<ApiResponse<Video>>

    @POST("videos/{id}/view")
    suspend fun recordView(@Path("id") id: Int): Response<ApiResponse<Unit>>

    @GET("search")
    suspend fun search(
        @Query("q") query: String,
        @Query("type") type: String? = null, // video, channel, both
        @Query("page") page: Int? = null
    ): Response<ApiResponse<SearchResponse>>
}
