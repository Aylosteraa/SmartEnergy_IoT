package com.example.smartcounter.features.history.presentation

import android.util.Log
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.smartcounter.data.preferences.MeterPreferences
import com.example.smartcounter.features.history.data.ChartPoint
import com.example.smartcounter.features.history.data.HistoryRepository
import com.example.smartcounter.features.profile.data.Meter
import com.example.smartcounter.features.profile.data.MeterApi
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.launch



class HistoryViewModel(private val repository: HistoryRepository) : ViewModel() {
    private val _year = MutableStateFlow<List<ChartPoint>>(emptyList())
    val year: StateFlow<List<ChartPoint>> = _year.asStateFlow()

    private val _days = MutableStateFlow<List<ChartPoint>>(emptyList())
    val days: StateFlow<List<ChartPoint>> = _days.asStateFlow()

    private val _week = MutableStateFlow<List<ChartPoint>>(emptyList())
    val week: StateFlow<List<ChartPoint>> = _week.asStateFlow()

    private val _hourlyAvg = MutableStateFlow<List<ChartPoint>>(emptyList())
    val hourlyAvg: StateFlow<List<ChartPoint>> = _hourlyAvg.asStateFlow()

    private val _dayOfWeekAvg = MutableStateFlow<List<ChartPoint>>(emptyList())
    val dayOfWeekAvg: StateFlow<List<ChartPoint>> = _dayOfWeekAvg.asStateFlow()

    private val _hourMessage = MutableStateFlow<String?>(null)
    val hourMessage: StateFlow<String?> = _hourMessage.asStateFlow()

    private val _weekMessage = MutableStateFlow<String?>(null)
    val weekMessage: StateFlow<String?> = _weekMessage.asStateFlow()

    private val _weekComparison = MutableStateFlow<Pair<List<ChartPoint>, List<ChartPoint>>?>(null)
    val weekComparison: StateFlow<Pair<List<ChartPoint>, List<ChartPoint>>?> = _weekComparison.asStateFlow()

    private val _monthComparison = MutableStateFlow<Pair<List<ChartPoint>, List<ChartPoint>>?>(null)
    val monthComparison: StateFlow<Pair<List<ChartPoint>, List<ChartPoint>>?> = _monthComparison.asStateFlow()

    private val _yearComparison = MutableStateFlow<Pair<List<ChartPoint>, List<ChartPoint>>?>(null)
    val yearComparison: StateFlow<Pair<List<ChartPoint>, List<ChartPoint>>?> = _yearComparison.asStateFlow()


    fun fetchYear() {
        Log.d("HistoryViewModel", "fetchYear() called")
        viewModelScope.launch {
            try {
                val result = repository.getYear()
                Log.d("HistoryViewModel", "Received ${result.data.size} items")
                _year.value = result.data
            } catch (e: Exception) {
                Log.e("HistoryViewModel", "Error fetching year data", e)
            }
        }
    }

    fun fetchDaysMonth() {
        Log.d("HistoryViewModel", "fetchDaysMonth() called")
        viewModelScope.launch {
            try {
                val result = repository.getMonth()
                Log.d("HistoryViewModel", "Received ${result.data.size} items")
                _days.value = result.data
            } catch (e: Exception) {
                Log.e("HistoryViewModel", "Error fetching year data", e)
            }
        }
    }

    fun fetchDaysWeek() {
        Log.d("HistoryViewModel", "fetchDaysMonth() called")
        viewModelScope.launch {
            try {
                val result = repository.getWeek()
                Log.d("HistoryViewModel", "Received ${result.data.size} items")
                _week.value = result.data
            } catch (e: Exception) {
                Log.e("HistoryViewModel", "Error fetching year data", e)
            }
        }
    }

    fun fetchAvgHour() {
        Log.d("HistoryViewModel", "fetchAvgHour() called")
        viewModelScope.launch {
            try {
                val result = repository.getAvgHour()
                Log.d("HistoryViewModel", "Received ${result.data.size} items for hourly avg")
                _hourlyAvg.value = result.data
                _hourMessage.value = result.message
            } catch (e: Exception) {
                Log.e("HistoryViewModel", "Error fetching avg hour data", e)
            }
        }
    }

    fun fetchAvgDayOfWeek() {
        Log.d("HistoryViewModel", "fetchAvgDayOfWeek() called")
        viewModelScope.launch {
            try {
                val result = repository.getAvgDayOfWeek()
                Log.d("HistoryViewModel", "Received ${result.data.size} items for day of week avg")
                _dayOfWeekAvg.value = result.data
                _weekMessage.value = result.message
            } catch (e: Exception) {
                Log.e("HistoryViewModel", "Error fetching avg day of week data", e)
            }
        }
    }

    fun fetchWeekComparison() {
        viewModelScope.launch {
            try {
                val result = repository.compareWeek()
                _weekComparison.value = result.current to result.previous
            } catch (e: Exception) {
                _weekComparison.value = null
            }
        }
    }

    fun fetchMonthComparison() {
        viewModelScope.launch {
            val result = repository.compareMonth()
            _monthComparison.value = result.current to result.previous
        }
    }

    fun fetchYearComparison() {
        viewModelScope.launch {
            val result = repository.compareYear()
            _yearComparison.value = result.current to result.previous
        }
    }

}

