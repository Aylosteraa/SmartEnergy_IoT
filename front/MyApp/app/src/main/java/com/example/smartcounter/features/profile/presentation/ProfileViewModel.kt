package com.example.smartcounter.features.profile.presentation

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.smartcounter.features.profile.data.*
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.launch

class ProfileViewModel(
    private val userApi: UserApi,
    private val meterApi: MeterApi,
    private val tokenProvider: () -> String
) : ViewModel() {

    private val _userInfo = MutableStateFlow<UserInfo?>(null)
    val userInfo: StateFlow<UserInfo?> = _userInfo

    private val _meters = MutableStateFlow<List<Meter>>(emptyList())
    val meters: StateFlow<List<Meter>> = _meters

    private val _selectedMeterId = MutableStateFlow<Int?>(null)
    val selectedMeterId: StateFlow<Int?> = _selectedMeterId

    val meterSerialInput = MutableStateFlow("")

    fun loadUserData() {
        viewModelScope.launch {
            val token = "Bearer ${tokenProvider()}"
            _userInfo.value = userApi.getUserInfo(token)
            _meters.value = meterApi.getUserMeters(token)
        }
    }

    fun selectMeter(id: Int) {
        _selectedMeterId.value = id
    }

    fun addMeter() {
        viewModelScope.launch {
            val token = "Bearer ${tokenProvider()}"
            val serial = meterSerialInput.value
            val added = meterApi.addMeterToUser(token, AddMeterRequest(serial))
            _meters.update { it + added }
            meterSerialInput.value = ""
        }
    }

    fun updateSolarPanelStatus(meterId: Int, newValue: Boolean) {
        viewModelScope.launch {
            val token = "Bearer ${tokenProvider()}"
            try {
                val updated = meterApi.updateSolarPanel(
                    token = token,
                    meterId = meterId,
                    request = UpdateSolarPanelRequest(has_solar_panel = newValue)
                )
                _meters.update { list ->
                    list.map { if (it.id == meterId) updated else it }
                }
            } catch (e: Exception) {
            }
        }
    }

}
