package com.example.smartcounter.features.history.data

import retrofit2.http.*
import com.google.gson.annotations.SerializedName

interface AnalyticsApiService {
    @GET("/analytics/year")
    suspend fun getYear(@Query("meter_id") meterId: Int = 1): AnalyticsResponse

    @GET("/analytics/month")
    suspend fun getMonth(@Query("meter_id") meterId: Int = 1): AnalyticsResponse

    @GET("/analytics/week")
    suspend fun getWeek(@Query("meter_id") meterId: Int = 1): AnalyticsResponse

    @GET("/analytics/avg/year")
    suspend fun getAvgYear(@Query("meter_id") meterId: Int = 1): AnalyticsResponse

    @GET("/analytics/avg/hour")
    suspend fun getAvgHour(@Query("meter_id") meterId: Int = 1): AnalyticsResponse1

    @GET("/analytics/avg/day_of_week")
    suspend fun getAvgDayOfWeek(@Query("meter_id") meterId: Int = 1): AnalyticsResponse1

    @GET("/analytics/compare/year")
    suspend fun compareYear(@Query("meter_id") meterId: Int = 1): CompareResponse

    @GET("/analytics/compare/month")
    suspend fun compareMonth(@Query("meter_id") meterId: Int = 1): CompareResponse

    @GET("/analytics/compare/week")
    suspend fun compareWeek(@Query("meter_id") meterId: Int = 1): CompareResponse
}

data class AnalyticsResponse(val data: List<ChartPoint>)

data class AnalyticsResponse1(
    val data: List<ChartPoint>,
    val message: String = ""
)

data class ChartPoint(
    val label: String,
    val value: Float,
    val extra: String = ""
)

data class CompareResponse(
    val current: List<ChartPoint>,
    val previous: List<ChartPoint>
)


