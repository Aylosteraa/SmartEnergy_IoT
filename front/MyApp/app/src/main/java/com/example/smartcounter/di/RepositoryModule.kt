package com.example.smartcounter.di

import com.example.smartcounter.features.auth.data.AuthRepository
import com.example.smartcounter.features.history.data.HistoryRepository
import com.example.smartcounter.features.home.data.*
import com.example.smartcounter.features.notification.data.MessageRepository
import org.koin.dsl.module

val repositoryModule = module {
    single { AuthRepository(get()) }
    single { HistoryRepository(get()) }
    single<EnergyRepository> { EnergyRepositoryImpl(get()) }
    single<HomeMeterRepository> { HomeMeterRepositoryImpl(get()) }
    single {MessageRepository(get()) }

}

