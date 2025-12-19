package com.example.smartcounter.features.home.presentation


import android.util.Log
import androidx.compose.foundation.layout.*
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
import java.time.LocalDateTime
import java.time.format.DateTimeFormatter

@Composable
fun BlackoutTable(viewModel: HomeViewModel) {
    val blackouts by viewModel.blackouts.collectAsState()

    Column {
        Text("Планові відключення сьогодні:", Modifier.align(CenterHorizontally), style = MaterialTheme.typography.headlineMedium)
        Spacer(modifier = Modifier.height(16.dp))
        if (blackouts.isEmpty()) {
            Text("Немає відключень")
        } else {
            // Шапка таблиці
            Divider()
            Row {
                Divider(
                    modifier = Modifier
                        .height(35.dp)
                        .width(1.dp)
                )
                Text("Початок", modifier = Modifier
                    .weight(1f)
                    .padding(horizontal = 48.dp, vertical = 5.dp))
                Divider(
                    modifier = Modifier
                        .height(35.dp)
                        .width(1.dp)
                )
                Text("Кінець", modifier = Modifier
                    .weight(1f)
                    .padding(horizontal = 48.dp, vertical = 5.dp))
                Divider(
                    modifier = Modifier
                        .height(35.dp)
                        .width(1.dp)
                )
            }

//            Spacer(modifier = Modifier.height(8.dp))
            Divider()
            blackouts.forEach { blackout ->
                Row {
                    Divider(
                        modifier = Modifier
                            .height(25.dp)
                            .width(1.dp)
                    )
                    Text(

                        text = blackout.start_time.formatDateTime(),
                        modifier = Modifier.weight(1f)
                            .padding(horizontal = 4.dp)
                    )
                    Divider(
                        modifier = Modifier
                            .height(25.dp)
                            .width(1.dp)
                    )
                    Text(
                        text = blackout.end_time.formatDateTime(),
                        modifier = Modifier.weight(1f)
                            .padding(horizontal = 4.dp)
                    )
                    Divider(
                        modifier = Modifier
                            .height(25.dp) // Висота заповнює всю доступну висоту
                            .width(1.dp) // Ширина лінії
                    )
                }
//                Spacer(modifier = Modifier.height(8.dp))
                Divider()
            }
        }
    }
}

fun String.formatDateTime(): String {
    return try {
        val inputFormatter = DateTimeFormatter.ISO_DATE_TIME
        val outputFormatter = DateTimeFormatter.ofPattern("HH:mm")
        val dateTime = LocalDateTime.parse(this, inputFormatter)
        dateTime.format(outputFormatter)
    } catch (e: Exception) {
        this // Якщо щось піде не так — повернемо оригінальний рядок
    }
}