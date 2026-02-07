# StreamFlix

StreamFlix is a modern Android video streaming application built with Kotlin. It supports multiple user roles, providing tailored experiences for Admins, Creators, and regular Users.

## 🚀 Features

- **Authentication System**: Secure Login and Registration with session management.
- **Role-Based Dashboards**:
    - **Admin**: System-wide management and analytics.
    - **Creator**: Content management and upload capabilities.
    - **User**: Video discovery and high-quality streaming.
- **Video Playback**: High-performance streaming powered by Android Media3 ExoPlayer.
- **Modern UI**: Clean, responsive design using ViewBinding and Material Design components.

## 🛠 Tech Stack

- **Language**: Kotlin
- **Networking**: [Retrofit 2](https://square.github.io/retrofit/) with Gson for API communication.
- **Asynchronous Work**: [Kotlin Coroutines](https://kotlinlang.org/docs/coroutines-overview.html).
- **Video Player**: [Android Media3 ExoPlayer](https://developer.android.com/guide/topics/media/exoplayer).
- **Image Loading**: [Glide](https://github.com/bumptech/glide) for efficient image caching and display.
- **Architecture**:
    - **ViewBinding**: To interact with UI components safely.
    - **ViewModel & LiveData**: For lifecycle-aware data management.
    - **Repository Pattern**: Abstracting data sources.

## 📁 Project Structure

```text
com.streamflix
├── data
│   ├── api           # Retrofit service definitions & API client
│   ├── preferences   # SharedPreferences for auth token & user data
│   └── models        # Data classes for API requests/responses
├── ui
│   ├── auth          # Login and Register activities
│   ├── dashboard     # Fragment-based dashboards (Admin, Creator, User)
│   └── adapter       # RecyclerView adapters for video listings
├── utils             # Common utility functions and constants
└── MainActivity.kt   # Root activity handling role-based navigation
```

## ⚙️ Setup Instructions

1. **Prerequisites**:
    - Android Studio Hedgehog or newer.
    - JDK 17.
    - Android SDK 34 (Compile SDK).

2. **Installation**:
    - Clone the repository.
    - Sync the project with Gradle files.
    - Update the `BASE_URL` in `com.streamflix.data.api.ApiClient` to point to your backend API.

3. **Running**:
    - Build and run the `:app` module on an emulator or physical device (Min SDK 24).

## 🔐 Authentication & Roles

The application determines the user experience based on the `role` field returned during login:
- `admin`: Redirects to `AdminDashboardFragment`.
- `creator`: Redirects to `CreatorDashboardFragment`.
- `user`: Redirects to `UserDashboardFragment`.

Tokens are stored securely in `AuthPreferences` and attached to outgoing requests via an OkHttp Interceptor.
