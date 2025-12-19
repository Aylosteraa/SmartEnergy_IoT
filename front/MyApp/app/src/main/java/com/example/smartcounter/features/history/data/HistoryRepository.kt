package com.example.smartcounter.features.history.data

import com.example.smartcounter.features.history.data.AnalyticsResponse

class HistoryRepository(
    private val api: AnalyticsApiService
) {
    suspend fun getYear() = api.getYear()
    suspend fun getMonth() = api.getMonth()
    suspend fun getWeek() = api.getWeek()
    suspend fun getAvgYear() = api.getAvgYear()
    suspend fun getAvgHour() = api.getAvgHour()
    suspend fun getAvgDayOfWeek() = api.getAvgDayOfWeek()
    suspend fun compareWeek() = api.compareWeek()
    suspend fun compareYear() = api.compareYear()
    suspend fun compareMonth() = api.compareMonth()
}
