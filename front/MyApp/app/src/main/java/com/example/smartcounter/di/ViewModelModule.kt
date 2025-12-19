package com.example.smartcounter.di

import com.example.smartcounter.features.auth.presentation.AuthViewModel
import com.example.smartcounter.features.history.presentation.HistoryViewModel
import com.example.smartcounter.features.home.presentation.HomeViewModel
import com.example.smartcounter.features.notification.presentation.MessageViewModel
import org.koin.androidx.viewmodel.dsl.viewModel
import org.koin.dsl.module

val viewModelModule = module {
    viewModel { AuthViewModel(get(), get(), get(), get()) }
    viewModel { HomeViewModel(get(), get(), get(), get()) }
    viewModel { HistoryViewModel(get()) }
    viewModel { MessageViewModel(get()) }
}

