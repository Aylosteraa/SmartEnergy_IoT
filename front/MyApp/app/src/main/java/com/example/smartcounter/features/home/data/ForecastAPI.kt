package com.example.smartcounter.features.home.data

import retrofit2.http.*

interface ForecastApi {
    @GET("analytics/forecast")
    suspend fun getForecast(@Query("meter_id") meterId: Int): ForecastResponse
}

data class ForecastResponse(
    val records: List<DailyForecast>,
    val today: Double,
    val month_forecast: Double
)

data class DailyForecast(
    val date: String,
    val kWh_pred: Double
)

