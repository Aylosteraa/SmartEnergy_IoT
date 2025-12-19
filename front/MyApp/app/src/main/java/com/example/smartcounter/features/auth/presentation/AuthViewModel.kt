package com.example.smartcounter.features.auth.presentation

import androidx.compose.runtime.*
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.smartcounter.data.preferences.MeterPreferences
import com.example.smartcounter.features.auth.data.AuthRepository
import com.example.smartcounter.features.auth.data.RegisterRequest
import com.example.smartcounter.features.profile.data.*
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.launch

class AuthViewModel(
    private val authRepository: AuthRepository,
    private val userApi: UserApi,
    private val meterApi: MeterApi,
    private val meterPrefs: MeterPreferences
) : ViewModel() {

    var token by mutableStateOf<String?>(null)
        private set

    var userInfo by mutableStateOf<UserInfo?>(null)
        private set

    var emailError by mutableStateOf<String?>(null)
    var passwordError by mutableStateOf<String?>(null)
    var serialNumberError by mutableStateOf<String?>(null)
    var generalError by mutableStateOf<String?>(null)

    fun login(email: String, password: String, onSuccess: () -> Unit) {
        emailError = null
        passwordError = null
        generalError = null

        viewModelScope.launch {
            try {
                if (email.isBlank()) {
                    emailError = "Email не може бути порожнім"
                    return@launch
                }
                if (password.length < 6) {
                    passwordError = "Пароль повинен містити щонайменше 6 символів"
                    return@launch
                }

                val response = authRepository.login(email, password)
                token = response.accessToken
                fetchUserInfo()
                fetchMeters()
                onSuccess()
            } catch (e: Exception) {
                generalError = "Невірні облікові дані або помилка з'єднання"
            }
        }
    }

    fun register(data: RegisterRequest, onSuccess: () -> Unit) {
        emailError = null
        passwordError = null
        serialNumberError = null
        generalError = null

        viewModelScope.launch {
            try {
                if (data.email.isBlank()) {
                    emailError = "Email не може бути порожнім"
                    return@launch
                }
                if (data.password.length < 6) {
                    passwordError = "Пароль повинен містити щонайменше 6 символів"
                    return@launch
                }
                if (data.serial_number.isBlank()) {
                    serialNumberError = "Серійний номер обов'язковий"
                    return@launch
                }

                val response = authRepository.register(data)
                token = response.accessToken
                fetchUserInfo()
                fetchMeters()
                onSuccess()
            } catch (e: Exception) {
                generalError = "Помилка під час реєстрації"
            }
        }
    }

    fun logout() {
        token = null
        userInfo = null
        meters = emptyList()
        selectedMeterId = null
        serialInput = ""
    }

    fun fetchUserInfo() {
        viewModelScope.launch {
            token?.let {
                userInfo = userApi.getUserInfo("Bearer $it")
            }
        }
    }

    var meters by mutableStateOf<List<Meter>>(emptyList())
        private set

    var selectedMeterId by mutableStateOf<Int?>(1)
        private set

    var serialInput by mutableStateOf("")
        private set

    fun fetchMeters() {
        viewModelScope.launch {
            token?.let {
                meters = meterApi.getUserMeters("Bearer $it")

                if (meters.isNotEmpty() && selectedMeterId == null) {
                    val firstId = meters.first().id
                    selectMeter(firstId)
                }

            }
        }
    }

    fun selectMeter(id: Int) {
        selectedMeterId = id
        viewModelScope.launch {
            meterPrefs.saveSelectedMeterId(id)
        }
    }

    fun updateSerialInput(value: String) {
        serialInput = value
    }

    fun addMeter() {
        viewModelScope.launch {
            token?.let {
                val added = meterApi.addMeterToUser("Bearer $it", AddMeterRequest(serialInput))
                meters = meters + added
                serialInput = ""
            }
        }
    }

    fun updateSolarPanelStatus(meterId: Int, newValue: Boolean) {
        viewModelScope.launch {
            token?.let {
                try {
                    val updated = meterApi.updateSolarPanel(
                        token = "Bearer $it",
                        meterId = meterId,
                        request = UpdateSolarPanelRequest(has_solar_panel = newValue)
                    )
                    meters = meters.map { meter ->
                        if (meter.id == meterId) updated else meter
                    }
                } catch (e: Exception) {

                }
            }
        }
    }


}
