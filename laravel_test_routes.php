<?php

use Illuminate\Support\Facades\Route;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Log;
use Illuminate\Support\Str;

// Test endpoint
Route::get('api/v1/test', function() {
    return response()->json([
        'success' => true,
        'message' => 'StreamFlix API v1 is working!',
        'data' => [
            'app' => 'StreamFlix',
            'version' => '1.0.0',
            'status' => 'online',
            'timestamp' => now()->toDateTimeString()
        ]
    ]);
});

// Test login endpoint (for Android testing)
Route::post('api/v1/login', function(Request $request) {
    Log::info('Login request received:', $request->all());

    // Simple hardcoded test - replace with real authentication
    $validCredentials = [
        'test@streamflix.com' => 'password123',
        'admin@streamflix.com' => 'admin123'
    ];

    $email = $request->input('email');
    $password = $request->input('password');

    if (isset($validCredentials[$email]) && $validCredentials[$email] === $password) {
        return response()->json([
            'success' => true,
            'message' => 'Login successful',
            'data' => [
                'token' => 'test_token_' . Str::random(32),
                'user' => [
                    'id' => 1,
                    'name' => 'Test User',
                    'email' => $email,
                    'role' => $email === 'admin@streamflix.com' ? 'admin' : 'user',
                    'created_at' => now()->toDateTimeString()
                ]
            ]
        ]);
    }

    return response()->json([
        'success' => false,
        'message' => 'Invalid credentials'
    ], 401);
});

// Test register endpoint (for Android testing)
Route::post('api/v1/register', function(Request $request) {
    Log::info('Register request received:', $request->all());

    $name = $request->input('name');
    $email = $request->input('email');
    $password = $request->input('password');

    // Basic validation
    if (!$name || !$email || !$password) {
        return response()->json([
            'success' => false,
            'message' => 'Validation failed',
            'errors' => ['name' => ['The name field is required.']]
        ], 422);
    }

    return response()->json([
        'success' => true,
        'message' => 'Registration successful',
        'data' => [
            'token' => 'test_token_' . Str::random(32),
            'user' => [
                'id' => rand(10, 1000),
                'name' => $name,
                'email' => $email,
                'role' => 'user',
                'created_at' => now()->toDateTimeString()
            ]
        ]
    ], 201);
});


// Test videos endpoint
Route::get('api/v1/videos', function() {
    return response()->json([
        'success' => true,
        'data' => [
            [
                'id' => 1,
                'title' => 'Introduction to StreamFlix',
                'description' => 'Learn how to use our streaming platform',
                'video_url' => 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/BigBuckBunny.mp4',
                'thumbnail_url' => 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/images/BigBuckBunny.jpg',
                'duration' => 596,
                'views' => 1500,
                'likes_count' => 120,
                'is_liked' => false,
                'category' => 'Tutorial',
                'user_id' => 1,
                'created_at' => '2024-01-29T10:00:00.000000Z'
            ],
            [
                'id' => 2,
                'title' => 'Android Development Tips',
                'description' => 'Best practices for Android app development',
                'video_url' => 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ElephantsDream.mp4',
                'thumbnail_url' => 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/images/ElephantsDream.jpg',
                'duration' => 653,
                'views' => 2800,
                'likes_count' => 210,
                'is_liked' => true,
                'category' => 'Education',
                'user_id' => 1,
                'created_at' => '2024-01-29T11:00:00.000000Z'
            ]
        ]
    ]);
});
