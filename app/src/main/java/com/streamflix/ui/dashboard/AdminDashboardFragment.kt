package com.streamflix.ui.dashboard

import android.app.AlertDialog
import android.content.Intent
import android.os.Bundle
import android.util.Log
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.Toast
import androidx.fragment.app.Fragment
import androidx.lifecycle.lifecycleScope
import com.streamflix.data.api.ApiClient
import com.streamflix.data.api.models.AdminDashboardData
import com.streamflix.data.api.models.User
import com.streamflix.utils.Prefs
import com.streamflix.databinding.FragmentAdminDashboardBinding
import com.streamflix.ui.adapter.UserAdapter
import com.streamflix.ui.auth.LoginActivity
import kotlinx.coroutines.launch

class AdminDashboardFragment : Fragment() {
    private var _binding: FragmentAdminDashboardBinding? = null
    private val binding get() = _binding!!
    private lateinit var userAdapter: UserAdapter

    override fun onCreateView(inflater: LayoutInflater, container: ViewGroup?, savedInstanceState: Bundle?): View {
        _binding = FragmentAdminDashboardBinding.inflate(inflater, container, false)
        return binding.root
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)

        val user = Prefs.getUser(requireContext())
        if (user != null) {
            binding.tvAdminWelcome.text = "Welcome, ${user.name} (Administrator)"
        }
        
        setupRecyclerView()
        setupClickListeners()
        setupSwipeRefresh()
        loadDashboardStats()
    }

    private fun setupRecyclerView() {
        userAdapter = UserAdapter(
            onEditClick = { user ->
                showEditUserDialog(user)
            },
            onDeleteClick = { user ->
                showDeleteConfirmation(user)
            }
        )
        binding.rvUsers.adapter = userAdapter
    }

    private fun setupClickListeners() {
        binding.btnLogout.setOnClickListener {
            logout()
        }

        binding.btnManageUsersLink.setOnClickListener {
            showUserManagement(true)
        }
        
        binding.btnUserManagement.setOnClickListener {
            showUserManagement(true)
        }

        binding.btnBackToDashboard.setOnClickListener {
            showUserManagement(false)
        }

        binding.btnAddUser.setOnClickListener {
            Toast.makeText(requireContext(), "Opening 'Add New User' screen", Toast.LENGTH_SHORT).show()
        }

        binding.btnPendingVideos.setOnClickListener {
            Toast.makeText(requireContext(), "🎬 Content Moderation clicked", Toast.LENGTH_SHORT).show()
        }
    }

    private fun showUserManagement(show: Boolean) {
        if (show) {
            binding.layoutDashboardHome.visibility = View.GONE
            binding.layoutUserList.visibility = View.VISIBLE
            loadAllUsers()
        } else {
            binding.layoutDashboardHome.visibility = View.VISIBLE
            binding.layoutUserList.visibility = View.GONE
            loadDashboardStats()
        }
        binding.mainScrollView.smoothScrollTo(0, 0)
    }

    private fun setupSwipeRefresh() {
        binding.swipeRefresh.setOnRefreshListener {
            if (binding.layoutUserList.visibility == View.VISIBLE) {
                loadAllUsers()
            } else {
                loadDashboardStats()
            }
        }
    }

    private fun loadAllUsers() {
        binding.swipeRefresh.isRefreshing = true
        viewLifecycleOwner.lifecycleScope.launch {
            try {
                val apiService = ApiClient.getApiService(requireContext())
                val response = apiService.getAdminUsers()
                
                if (response.isSuccessful && response.body()?.success == true) {
                    val users = response.body()?.data?.data ?: emptyList()
                    userAdapter.submitList(users)
                } else {
                    Toast.makeText(requireContext(), "Failed to load users", Toast.LENGTH_SHORT).show()
                }
            } catch (e: Exception) {
                Log.e("AdminDashboard", "Error loading users", e)
                Toast.makeText(requireContext(), "Connection error", Toast.LENGTH_SHORT).show()
            } finally {
                binding.swipeRefresh.isRefreshing = false
            }
        }
    }

    private fun loadDashboardStats() {
        binding.swipeRefresh.isRefreshing = true
        viewLifecycleOwner.lifecycleScope.launch {
            try {
                val apiService = ApiClient.getApiService(requireContext())
                val response = apiService.getAdminDashboard()
                
                if (response.isSuccessful && response.body()?.success == true) {
                    val data = response.body()?.data
                    data?.let { updateStatsUI(it) }
                }
            } catch (e: Exception) {
                Log.e("AdminDashboard", "Error loading stats", e)
            } finally {
                binding.swipeRefresh.isRefreshing = false
            }
        }
    }

    private fun updateStatsUI(data: AdminDashboardData) {
        binding.tvTotalUsers.text = data.users.total.toString()
        
        val user = Prefs.getUser(requireContext())
        if (user != null) {
            binding.tvAdminWelcome.text = "Welcome, ${user.name} (Administrator)"
            binding.tvAdminEmail.text = user.email
        }
    }

    private fun showDeleteConfirmation(user: User) {
        AlertDialog.Builder(requireContext())
            .setTitle("Delete User")
            .setMessage("Are you sure you want to delete ${user.name}?")
            .setPositiveButton("Delete") { _, _ ->
                deleteUser(user)
            }
            .setNegativeButton("Cancel", null)
            .show()
    }

    private fun deleteUser(user: User) {
        viewLifecycleOwner.lifecycleScope.launch {
            try {
                val apiService = ApiClient.getApiService(requireContext())
                val response = apiService.deleteUser(user.id)
                if (response.isSuccessful) {
                    Toast.makeText(requireContext(), "User deleted successfully", Toast.LENGTH_SHORT).show()
                    loadAllUsers()
                } else {
                    Toast.makeText(requireContext(), "Failed to delete user", Toast.LENGTH_SHORT).show()
                }
            } catch (e: Exception) {
                Toast.makeText(requireContext(), "Error: ${e.message}", Toast.LENGTH_SHORT).show()
            }
        }
    }

    private fun showEditUserDialog(user: User) {
        val context = requireContext()
        val layout = LinearLayout(context).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(50, 20, 50, 0)
        }

        val nameInput = EditText(context).apply {
            hint = "Name"
            setText(user.name)
        }
        val emailInput = EditText(context).apply {
            hint = "Email"
            setText(user.email)
        }
        val roleInput = EditText(context).apply {
            hint = "Role (user/admin/creator)"
            setText(user.role)
        }

        layout.addView(nameInput)
        layout.addView(emailInput)
        layout.addView(roleInput)

        AlertDialog.Builder(context)
            .setTitle("Edit User")
            .setView(layout)
            .setPositiveButton("Update") { _, _ ->
                val updatedData = mapOf(
                    "name" to nameInput.text.toString(),
                    "email" to emailInput.text.toString(),
                    "role" to roleInput.text.toString()
                )
                updateUser(user.id, updatedData)
            }
            .setNegativeButton("Cancel", null)
            .show()
    }

    private fun updateUser(userId: Int, data: Map<String, String>) {
        viewLifecycleOwner.lifecycleScope.launch {
            try {
                val apiService = ApiClient.getApiService(requireContext())
                val response = apiService.updateUser(userId, data)
                if (response.isSuccessful) {
                    Toast.makeText(requireContext(), "User updated successfully", Toast.LENGTH_SHORT).show()
                    loadAllUsers()
                } else {
                    Toast.makeText(requireContext(), "Failed to update user", Toast.LENGTH_SHORT).show()
                }
            } catch (e: Exception) {
                Toast.makeText(requireContext(), "Error: ${e.message}", Toast.LENGTH_SHORT).show()
            }
        }
    }

    private fun logout() {
        Prefs.clear(requireContext())
        Toast.makeText(requireContext(), "Logged out successfully", Toast.LENGTH_SHORT).show()
        val intent = Intent(requireContext(), LoginActivity::class.java)
        intent.flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TASK
        startActivity(intent)
        requireActivity().finishAffinity()
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null
    }
}
