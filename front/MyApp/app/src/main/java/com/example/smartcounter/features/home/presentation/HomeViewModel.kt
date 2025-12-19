package com.example.smartcounter.features.home.presentation

import android.util.Log
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.smartcounter.features.home.data.BlackoutApi
import com.example.smartcounter.features.home.data.BlackoutResponse
import com.example.smartcounter.features.home.data.EnergyRepository
import com.example.smartcounter.features.home.data.ForecastApi
import com.example.smartcounter.features.home.data.HomeMeterRepository
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.launch


class HomeViewModel(
    private val energyRepo: EnergyRepository,
    private val meterRepo: HomeMeterRepository,
    private val forecastApi: ForecastApi,
    private val blackoutApi: BlackoutApi
) : ViewModel() {

    private val _serial = MutableStateFlow("Завантаження...")
    val serial: StateFlow<String> = _serial

    private val _address = MutableStateFlow("Завантаження...")
    val address: StateFlow<String> = _address

    private val _energy = MutableStateFlow("0.000")
    val energy: StateFlow<String> = _energy

    private val _todayUsage = MutableStateFlow(0.0)
    val todayUsage: StateFlow<Double> = _todayUsage

    private val _monthForecast = MutableStateFlow(0.0)
    val monthForecast: StateFlow<Double> = _monthForecast

    private val _blackouts = MutableStateFlow<List<BlackoutResponse>>(emptyList())
    val blackouts: StateFlow<List<BlackoutResponse>> = _blackouts

    private val meterId = 1

    init {
        fetchMeter()
        startIncrementLoop()
//        startSaveLoop()
        loadForecast()
        loadBlackouts()
    }

    fun loadBlackouts() {
        viewModelScope.launch {
            try {
                val result = blackoutApi.getTodayBlackouts(meterId)
                _blackouts.value = result
            } catch (e: Exception) {
                Log.e("HomeViewModel", "Blackout load error", e)
            }
        }
    }

    fun fetchMeter() {
        viewModelScope.launch {
            val meter = meterRepo.getMeter(meterId)
            _serial.value = meter.serial_number
            _address.value = "${meter.street}, ${meter.house_num}, ${meter.city}"
        }
    }

    fun startIncrementLoop() {
        viewModelScope.launch {
            while (true) {
                val total = energyRepo.incrementEnergy(meterId)
                _energy.value = "%.3f".format(total)
                delay(10_000)
            }
        }
    }

    fun startSaveLoop() {
        viewModelScope.launch {
            while (true) {
                delay(60 * 60 * 1000)
                energyRepo.saveEnergy(meterId)
            }
        }
    }

    fun loadForecast() {
        viewModelScope.launch {
            try {
                val forecast = forecastApi.getForecast(meterId)
                _todayUsage.value = forecast.today

                _monthForecast.value = forecast.month_forecast
            } catch (e: Exception) {
                Log.e("HomeViewModel", "Forecast load error", e)
            }
        }
    }
}


