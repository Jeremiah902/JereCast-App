package com.streamflix.ui.dashboard

import android.content.Intent
import android.os.Bundle
import android.util.Log
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.Button
import android.widget.Toast
import androidx.fragment.app.Fragment
import androidx.lifecycle.lifecycleScope
import com.streamflix.MainActivity
import com.streamflix.data.api.ApiClient
import com.streamflix.data.api.models.CreatorDashboardData
import com.streamflix.utils.Prefs
import com.streamflix.databinding.FragmentCreatorDashboardBinding
import com.streamflix.ui.auth.LoginActivity
import kotlinx.coroutines.launch

class CreatorDashboardFragment : Fragment() {
    private var _binding: FragmentCreatorDashboardBinding? = null
    private val binding get() = _binding!!

    override fun onCreateView(inflater: LayoutInflater, container: ViewGroup?, savedInstanceState: Bundle?): View {
        _binding = FragmentCreatorDashboardBinding.inflate(inflater, container, false)
        return binding.root
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        
        setupUI()
        setupClickListeners()
        setupSwipeRefresh()
        loadCreatorStats()
    }

    private fun setupUI() {
        val user = Prefs.getUser(requireContext())
        if (user != null) {
            binding.tvWelcomeName.text = "Welcome back, ${user.name}!"
            binding.tvChannelName.text = "Channel: ${user.channelName ?: "Set up your channel name"}"
        } else {
            // Handle user not found, maybe redirect to login
        }
    }

    private fun setupClickListeners() {
        binding.btnUploadVideo.setOnClickListener {
            Toast.makeText(requireContext(), "Opening Upload Video", Toast.LENGTH_SHORT).show()
        }

        binding.btnStartUploading.setOnClickListener {
            Toast.makeText(requireContext(), "Start Uploading clicked", Toast.LENGTH_SHORT).show()
        }

        binding.btnMyVideos.setOnClickListener {
            Toast.makeText(requireContext(), "Opening My Videos", Toast.LENGTH_SHORT).show()
        }

        binding.btnAnalytics.setOnClickListener {
            Toast.makeText(requireContext(), "Opening Analytics", Toast.LENGTH_SHORT).show()
        }

        binding.btnViewSite.setOnClickListener {
            Toast.makeText(requireContext(), "Viewing Public Site", Toast.LENGTH_SHORT).show()
        }

        binding.btnLogout.setOnClickListener {
            (activity as? MainActivity)?.onLogout()
        }
    }

    private fun setupSwipeRefresh() {
        binding.swipeRefresh.setOnRefreshListener {
            loadCreatorStats()
        }
    }

    private fun loadCreatorStats() {
        binding.swipeRefresh.isRefreshing = true
        binding.retryButton.visibility = View.GONE // Hide retry button when loading

        viewLifecycleOwner.lifecycleScope.launch {
            try {
                val apiService = ApiClient.getApiService(requireContext())
                val response = apiService.getCreatorDashboard()
                
                if (response.isSuccessful && response.body()?.success == true) {
                    val dashboardData = response.body()?.data
                    if (dashboardData != null) {
                        updateDashboardUI(dashboardData)
                    } else {
                        showError("No data available.")
                    }
                } else {
                    val errorBody = response.errorBody()?.string() ?: "Unknown error"
                    showError("Failed to load dashboard data. Please try again.")
                    Log.e("CreatorDashboard", "Error: ${response.message()}, Body: $errorBody")
                }
            } catch (e: Exception) {
                showError("An error occurred. Please try again.")
                Log.e("CreatorDashboard", "Exception loading stats", e)
            } finally {
                binding.swipeRefresh.isRefreshing = false
            }
        }
    }

    private fun updateDashboardUI(dashboardData: CreatorDashboardData) {
        binding.tvStatUploads.text = dashboardData.totalVideos.toString()
        binding.tvStatViews.text = dashboardData.totalViews.toString()
        binding.tvStatSubscribers.text = dashboardData.subscribers.toString()
        binding.tvStatEarnings.text = "$${dashboardData.monthlyEarnings}"
    }

    private fun showError(message: String) {
        Toast.makeText(requireContext(), message, Toast.LENGTH_LONG).show()
        binding.retryButton.visibility = View.VISIBLE
        binding.retryButton.setOnClickListener { loadCreatorStats() }
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null
    }
}
