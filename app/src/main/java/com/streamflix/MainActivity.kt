package com.streamflix

import android.content.Intent
import android.os.Bundle
import android.view.Menu
import android.view.MenuItem
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.fragment.app.Fragment
import com.streamflix.ui.auth.LoginActivity
import com.streamflix.ui.dashboard.AdminDashboardFragment
import com.streamflix.ui.dashboard.CreatorDashboardFragment
import com.streamflix.ui.dashboard.UserDashboardFragment
import com.streamflix.utils.Prefs

class MainActivity : AppCompatActivity() {
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        
        if (!Prefs.isLoggedIn(this)) {
            redirectToLogin()
            return
        }
        
        setupContent()
    }

    private fun setupContent() {
        val containerId = android.view.View.generateViewId()
        val frameLayout = android.widget.FrameLayout(this).apply { id = containerId }
        setContentView(frameLayout)

        if (supportFragmentManager.findFragmentById(containerId) == null) {
            val role = Prefs.getUser(this)?.role?.lowercase() ?: "user"
            val fragment = when (role) {
                "admin" -> AdminDashboardFragment()
                "creator" -> CreatorDashboardFragment()
                else -> UserDashboardFragment()
            }
            loadFragment(fragment, containerId)
        }

        supportActionBar?.title = Prefs.getUser(this)?.role?.replaceFirstChar { it.uppercase() }
    }
    
    private fun loadFragment(fragment: Fragment, containerId: Int) {
        supportFragmentManager.beginTransaction()
            .replace(containerId, fragment)
            .commit()
    }

    override fun onCreateOptionsMenu(menu: Menu?): Boolean {
        menuInflater.inflate(R.menu.main_menu, menu)
        return true
    }

    override fun onOptionsItemSelected(item: MenuItem): Boolean {
        return when (item.itemId) {
            R.id.action_logout -> {
                onLogout()
                true
            }
            else -> super.onOptionsItemSelected(item)
        }
    }

    fun onLogout() {
        Prefs.clear(this)
        Toast.makeText(this, "You have been logged out.", Toast.LENGTH_SHORT).show()
        redirectToLogin()
    }

    private fun redirectToLogin() {
        val intent = Intent(this, LoginActivity::class.java)
        intent.flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TASK
        startActivity(intent)
        finishAffinity()
    }
}
