package com.example.smartcounter.features.auth.data

class AuthRepository(private val api: AuthApi) {
    suspend fun login(email: String, password: String): TokenResponse =
        api.login(email, password)

    suspend fun register(data: RegisterRequest): TokenResponse =
        api.register(data)
}