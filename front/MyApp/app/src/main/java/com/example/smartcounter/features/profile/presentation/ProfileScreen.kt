package com.example.smartcounter.features.profile.presentation

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.navigation.NavController
import com.example.smartcounter.features.auth.presentation.AuthViewModel
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.AccountCircle
import androidx.compose.material.icons.filled.Logout
import androidx.compose.ui.Alignment
import androidx.compose.ui.graphics.Color
import androidx.compose.foundation.verticalScroll
import androidx.compose.foundation.rememberScrollState

@Composable
fun ProfileScreen(viewModel: AuthViewModel, navController: NavController) {
    val userInfo = viewModel.userInfo
    val meters = viewModel.meters
    val selectedMeterId = viewModel.selectedMeterId
    val serialInput = viewModel.serialInput

    LaunchedEffect(Unit) {
        viewModel.fetchMeters()
    }

    Column(modifier = Modifier
        .fillMaxSize()
        .padding(16.dp)
        .verticalScroll(rememberScrollState())
    ) {

        Spacer(modifier = Modifier.height(96.dp))

        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(bottom = 16.dp),
            horizontalArrangement = Arrangement.End
        ) {
            IconButton(
                onClick = {
                    viewModel.logout()
                    navController.navigate("login") {
                        popUpTo(0)
                    }
                }
            ) {
                Icon(
                    imageVector = Icons.Default.Logout,
                    contentDescription = "Вийти",
                    tint = Color.Black
                )
            }
        }

        Spacer(modifier = Modifier.height(30.dp))

        Icon(
            imageVector = Icons.Default.AccountCircle,
            contentDescription = "User Avatar",
            modifier = Modifier
                .size(210.dp)
                .align(Alignment.CenterHorizontally)
                .padding(bottom = 16.dp),
            tint = Color.LightGray
        )

        userInfo?.let {
            Text("${it.first_name} ${it.last_name}",
                modifier = Modifier
                    .align(Alignment.CenterHorizontally),
                style = MaterialTheme.typography.headlineMedium
            )
        }

        Spacer(modifier = Modifier.height(32.dp))

        Text("Лічильник", style = MaterialTheme.typography.headlineMedium)
        Spacer(modifier = Modifier.height(8.dp))

        meters.forEach { meter ->
            Card(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(vertical = 4.dp)
                    .clickable { viewModel.selectMeter(meter.id) },
            ) {
                Column(modifier = Modifier.padding(12.dp)) {
                    Text("${meter.serial_number}")
                    Text("${meter.city}, ${meter.street} ${meter.house_num}")

                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(top = 8.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.SpaceBetween
                    ) {
                        Text("Сонячна панель підключена?")
                        Switch(
                            checked = meter.has_solar_panel,
                            onCheckedChange = { isChecked ->
                                viewModel.updateSolarPanelStatus(meter.id, isChecked)
                            },
                            colors = SwitchDefaults.colors(
                                checkedThumbColor = Color.Black,
                                uncheckedThumbColor = Color.Gray,
                                checkedTrackColor = Color.White,
                                uncheckedTrackColor = Color.White
                            )
                        )
                    }
                }
            }
        }


        Spacer(modifier = Modifier.height(16.dp))

        Spacer(modifier = Modifier.height(96.dp))

    }
}
