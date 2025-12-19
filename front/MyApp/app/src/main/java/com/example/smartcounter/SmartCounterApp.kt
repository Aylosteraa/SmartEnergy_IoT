package com.example.smartcounter

import android.app.Application
import com.example.smartcounter.data.preferences.MeterPreferences
import com.example.smartcounter.di.networkModule
import com.example.smartcounter.di.repositoryModule
import com.example.smartcounter.di.viewModelModule
import com.example.smartcounter.features.auth.data.AuthRepository
import com.example.smartcounter.features.auth.presentation.AuthViewModel
import com.example.smartcounter.features.profile.data.UserApi
import com.example.smartcounter.features.profile.data.MeterApi
import org.koin.android.ext.koin.androidContext
import org.koin.androidx.viewmodel.dsl.viewModel
import org.koin.core.context.startKoin
import org.koin.dsl.module

class SmartCounterApp : Application() {
    override fun onCreate() {
        super.onCreate()

        val appModule = module {
            viewModel { AuthViewModel(get<AuthRepository>(), get<UserApi>(), get<MeterApi>(), get<MeterPreferences>()) }
        }
        val preferenceModule = module {
            single { MeterPreferences(androidContext()) }
        }

        startKoin {
            androidContext(this@SmartCounterApp)
            modules(networkModule,
                appModule,
                preferenceModule,
                repositoryModule,
                viewModelModule)
        }
    }
}
