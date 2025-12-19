package com.example.smartcounter.features.home.data

import retrofit2.http.*

interface BlackoutApi {
    @GET("blackouts/today/{meter_id}")
    suspend fun getTodayBlackouts(@Path("meter_id") meterId: Int): List<BlackoutResponse>
}


data class BlackoutResponse(
    val id: Int,
    val meter_id: Int,
    val start_time: String,
    val end_time: String
)


