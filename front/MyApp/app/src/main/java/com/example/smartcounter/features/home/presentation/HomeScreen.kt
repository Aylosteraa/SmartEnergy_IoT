package com.example.smartcounter.features.home.presentation

import android.util.Log
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.ui.Alignment
import androidx.compose.ui.Alignment.Companion.CenterHorizontally
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import org.koin.androidx.compose.koinViewModel
import androidx.compose.runtime.getValue
import androidx.compose.ui.graphics.Color
import androidx.compose.foundation.verticalScroll
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.layout.asPaddingValues

@Composable
fun HomeScreen(
    viewModel: HomeViewModel = koinViewModel()
) {
    val serial by viewModel.serial.collectAsState()
    val address by viewModel.address.collectAsState()
    val energy by viewModel.energy.collectAsState()
    val today by viewModel.todayUsage.collectAsState()
    val forecast by viewModel.monthForecast.collectAsState()

    Column(modifier = Modifier
        .fillMaxSize()
        .verticalScroll(rememberScrollState())
        .padding(WindowInsets.navigationBars.asPaddingValues())
    ){
        Spacer(modifier = Modifier.height(150.dp))
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .padding(24.dp)
        ) {

            Box(
                modifier = Modifier
                    .size(360.dp)
                    .align(CenterHorizontally)
                    .background(Color.White, shape = CircleShape)
                    .border(width = 2.dp, color = Color.Black, shape = CircleShape),
                contentAlignment = Alignment.Center
            ) {
                Text(
                    text = "$energy",
                    style = MaterialTheme.typography.displayLarge,
                    color = Color.Black
                )
            }
            Spacer(modifier = Modifier.height(96.dp))
            Text(

                text = "Рекомендовано на місяць: %.3f кВт".format(forecast),
                style = MaterialTheme.typography.bodyLarge
            )
            Spacer(modifier = Modifier.height(16.dp))
            BlackoutTable(viewModel)

            Spacer(modifier = Modifier.height(WindowInsets.navigationBars.asPaddingValues().calculateBottomPadding() + 64.dp))
        }
    }

}




