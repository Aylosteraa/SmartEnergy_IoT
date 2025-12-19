package com.example.smartcounter.di

import com.example.smartcounter.features.auth.data.AuthApi
import com.example.smartcounter.features.auth.data.AuthRepository
import com.example.smartcounter.features.history.data.AnalyticsApiService
import com.example.smartcounter.features.profile.data.UserApi
import com.example.smartcounter.features.profile.data.MeterApi
import com.example.smartcounter.features.history.data.HistoryRepository
import com.example.smartcounter.features.home.data.BlackoutApi
import com.example.smartcounter.features.home.data.EnergyApi
import com.example.smartcounter.features.home.data.ForecastApi
import com.example.smartcounter.features.home.data.HomeMeterApi
import com.example.smartcounter.features.notification.data.MessageApiService
import okhttp3.OkHttpClient
import org.koin.dsl.module
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory

val networkModule = module {
    single {
        val okHttpClient = OkHttpClient.Builder().build()

        Retrofit.Builder()
            .baseUrl("http://10.0.2.2:8000/")
            .client(okHttpClient)
            .addConverterFactory(GsonConverterFactory.create())
            .build()
    }

    single { get<Retrofit>().create(AnalyticsApiService::class.java) }
    single { HistoryRepository(get()) }

    // API interfaces
    single { get<Retrofit>().create(AuthApi::class.java) }
    single { get<Retrofit>().create(UserApi::class.java) }
    single<MeterApi> { get<Retrofit>().create(MeterApi::class.java) }
    single { get<Retrofit>().create(AnalyticsApiService::class.java) }
    single { get<Retrofit>().create(EnergyApi::class.java) }
    single { get<Retrofit>().create(HomeMeterApi::class.java) }
    single { get<Retrofit>().create(ForecastApi::class.java) }
    single { get<Retrofit>().create(MessageApiService::class.java) }
    single { get<Retrofit>().create(BlackoutApi::class.java) }

    // Repositories and services
    single { AuthRepository(get()) }
//    single<AnalyticsApiService> { AnalyticsApiServiceImpl(get()) }
    single { HistoryRepository(get()) }
}
