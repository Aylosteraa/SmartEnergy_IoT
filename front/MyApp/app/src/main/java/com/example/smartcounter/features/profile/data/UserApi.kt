package com.example.smartcounter.features.profile.data

import retrofit2.http.GET
import retrofit2.http.Header

interface UserApi {
    @GET("users/data")
    suspend fun getUserInfo(
        @Header("Authorization") token: String
    ): UserInfo
}

data class UserInfo(
    val id: Int,
    val email: String,
    val first_name: String,
    val last_name: String
)