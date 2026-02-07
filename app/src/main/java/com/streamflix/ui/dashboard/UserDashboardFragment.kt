package com.streamflix.ui.dashboard

import android.content.Intent
import android.os.Bundle
import android.util.Log
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.Toast
import androidx.fragment.app.Fragment
import androidx.lifecycle.lifecycleScope
import androidx.recyclerview.widget.LinearLayoutManager
import com.streamflix.MainActivity
import com.streamflix.data.api.ApiClient
import com.streamflix.ui.adapter.VideoAdapter
import com.streamflix.utils.Prefs
import com.streamflix.databinding.FragmentUserDashboardBinding
import com.streamflix.ui.auth.LoginActivity
import com.streamflix.ui.player.PlayerActivity
import kotlinx.coroutines.launch

class UserDashboardFragment : Fragment() {
    private var _binding: FragmentUserDashboardBinding? = null
    private val binding get() = _binding!!

    private lateinit var trendingVideosAdapter: VideoAdapter
    private lateinit var popularVideosAdapter: VideoAdapter

    override fun onCreateView(inflater: LayoutInflater, container: ViewGroup?, savedInstanceState: Bundle?): View {
        _binding = FragmentUserDashboardBinding.inflate(inflater, container, false)
        return binding.root
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        
        setupUI()
        setupRecyclerViews()
        setupClickListeners()
        loadAllVideos()
    }

    private fun setupUI() {
        val user = Prefs.getUser(requireContext())
        if (user != null) {
            binding.tvUserName.text = "Welcome, ${user.name}!"
            binding.tvUserEmail.text = user.email
        }
    }

    private fun setupRecyclerViews() {
        trendingVideosAdapter = VideoAdapter { video ->
            lifecycleScope.launch {
                try {
                    val apiService = ApiClient.getApiService(requireContext())
                    val response = apiService.getVideoDetails(video.id)
                    if (response.isSuccessful && response.body()?.success == true) {
                        val videoDetails = response.body()?.data
                        if (videoDetails?.videoUrl != null) {
                            val intent = Intent(requireContext(), PlayerActivity::class.java).apply {
                                putExtra("video_url", videoDetails.videoUrl)
                            }
                            startActivity(intent)
                        } else {
                            Toast.makeText(requireContext(), "Video URL not found", Toast.LENGTH_SHORT).show()
                        }
                    } else {
                        Toast.makeText(requireContext(), "Failed to get video details", Toast.LENGTH_SHORT).show()
                    }
                } catch (e: Exception) {
                    Toast.makeText(requireContext(), "Error getting video details", Toast.LENGTH_SHORT).show()
                }
            }
        }
        binding.rvTrendingVideos.apply {
            layoutManager = LinearLayoutManager(context, LinearLayoutManager.HORIZONTAL, false)
            adapter = trendingVideosAdapter
        }

        popularVideosAdapter = VideoAdapter { video ->
            lifecycleScope.launch {
                try {
                    val apiService = ApiClient.getApiService(requireContext())
                    val response = apiService.getVideoDetails(video.id)
                    if (response.isSuccessful && response.body()?.success == true) {
                        val videoDetails = response.body()?.data
                        if (videoDetails?.videoUrl != null) {
                            val intent = Intent(requireContext(), PlayerActivity::class.java).apply {
                                putExtra("video_url", videoDetails.videoUrl)
                            }
                            startActivity(intent)
                        } else {
                            Toast.makeText(requireContext(), "Video URL not found", Toast.LENGTH_SHORT).show()
                        }
                    } else {
                        Toast.makeText(requireContext(), "Failed to get video details", Toast.LENGTH_SHORT).show()
                    }
                } catch (e: Exception) {
                    Toast.makeText(requireContext(), "Error getting video details", Toast.LENGTH_SHORT).show()
                }
            }
        }
        binding.rvPopularVideos.apply {
            layoutManager = LinearLayoutManager(context)
            adapter = popularVideosAdapter
        }
    }

    private fun setupClickListeners() {
        binding.cardMyList.setOnClickListener {
            Toast.makeText(requireContext(), "Let's start watching!", Toast.LENGTH_SHORT).show()
        }

        binding.btnLogout.setOnClickListener {
            (activity as? MainActivity)?.onLogout()
        }
    }

    private fun loadAllVideos() {
        binding.swipeRefresh.isRefreshing = true
        lifecycleScope.launch {
            try {
                val apiService = ApiClient.getApiService(requireContext())
                val trendingResponse = apiService.getTrendingVideos()
                val popularResponse = apiService.getPopularVideos()

                if (trendingResponse.isSuccessful && trendingResponse.body()?.success == true) {
                    trendingVideosAdapter.submitList(trendingResponse.body()?.data?.data)
                } else {
                    Log.e("UserDashboard", "Failed to load trending videos: ${trendingResponse.message()}")
                }

                if (popularResponse.isSuccessful && popularResponse.body()?.success == true) {
                    popularVideosAdapter.submitList(popularResponse.body()?.data?.data)
                } else {
                    Log.e("UserDashboard", "Failed to load popular videos: ${popularResponse.message()}")
                }

            } catch (e: Exception) {
                Log.e("UserDashboard", "Error loading videos", e)
            } finally {
                binding.swipeRefresh.isRefreshing = false
            }
        }
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null
    }
}
