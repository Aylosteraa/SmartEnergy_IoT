package com.example.smartcounter.features.history.presentation

import android.util.Log
import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.compose.runtime.*
import org.koin.androidx.compose.koinViewModel
import androidx.compose.ui.*
import androidx.compose.ui.graphics.Color
import com.example.smartcounter.features.history.data.ChartPoint
import java.time.LocalDate
import java.time.Month
import java.time.format.TextStyle
import java.util.Locale
import androidx.compose.foundation.verticalScroll
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.layout.asPaddingValues

@Composable
fun HistoryScreen(viewModel: HistoryViewModel = koinViewModel()) {
    val year by viewModel.year.collectAsState()
    val dayByMonth by viewModel.days.collectAsState()
    val dayByWeek by viewModel.week.collectAsState()

    LaunchedEffect(Unit) {
        try {
            viewModel.fetchYear()
            viewModel.fetchDaysMonth()
            viewModel.fetchDaysWeek()
        } catch (e: Exception) {
            Log.e("HistoryScreen", "Error in fetchYear: ${e.message}", e)
        }
    }

    var selected by remember { mutableStateOf(0) }

    val displayPoints = remember(selected, year, dayByMonth, dayByWeek) {
        when (selected) {
            0 -> getChartPointsForYear(year)
            1 -> getChartPointsForMonth(dayByMonth)
            2 -> getChartPointsForWeek(dayByWeek)
            else -> year
        }
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(16.dp)
            .verticalScroll(rememberScrollState())
//            .padding(WindowInsets.navigationBars.asPaddingValues())
    ) {
        Spacer(Modifier.height(100.dp))

        if (displayPoints.isEmpty()) {
            CircularProgressIndicator(modifier = Modifier.align(Alignment.CenterHorizontally))
        } else {
            HistoryBarChart(points = displayPoints)
            Spacer(Modifier.height(32.dp))
        }

        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(vertical = 8.dp),
            horizontalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            val buttonModifier = Modifier.weight(1f)
            val selectedColors = ButtonDefaults.buttonColors(
                containerColor = Color.Black,
                contentColor = Color.White
            )

            val unselectedColors = ButtonDefaults.buttonColors(
                containerColor = Color.LightGray,
                contentColor = Color.DarkGray
            )

            Button(
                onClick = { selected = 0 },
                colors = if (selected == 0) selectedColors else unselectedColors,
                modifier = buttonModifier
            ) {
                Text("Рік")
            }

            Button(
                onClick = { selected = 1 },
                colors = if (selected == 1) selectedColors else unselectedColors,
                modifier = buttonModifier
            ) {
                Text("Місяць")
            }

            Button(
                onClick = { selected = 2 },
                colors = if (selected == 2) selectedColors else unselectedColors,
                modifier = buttonModifier
            ) {
                Text("Тиждень")
            }
        }

        Spacer(modifier = Modifier.height(16.dp))

        displayPoints.reversed().forEach {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(vertical = 4.dp),
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Text(text = it.extra.ifBlank { it.label })
                Text(text = "%.2f кВт".format(it.value))
            }
        }

        Spacer(modifier = Modifier.height(WindowInsets.navigationBars.asPaddingValues().calculateBottomPadding() + 64.dp))
    }
}
fun getChartPointsForMonth(rawData: List<ChartPoint>): List<ChartPoint> {
    val today = LocalDate.now()

    return (0 until 30).map { i ->
        val date = today.minusDays((29 - i).toLong())
        val day = date.dayOfMonth.toString()
        val formatted = "%02d-%02d-%d".format(date.dayOfMonth, date.monthValue, date.year)

        val value = rawData.find { it.label == day }?.value ?: 0f
        ChartPoint(label = day, value = value, extra = formatted)
    }
}

fun getChartPointsForYear(rawData: List<ChartPoint>): List<ChartPoint> {
    val now = LocalDate.now()

    val nominativeMonthNames = listOf(
        "Січень", "Лютий", "Березень", "Квітень", "Травень", "Червень",
        "Липень", "Серпень", "Вересень", "Жовтень", "Листопад", "Грудень"
    )

    return (1..12).map { monthsAgo ->
        val date = now.minusMonths(monthsAgo.toLong())
        val numericLabel = date.monthValue.toString()
        val shortLabel = date.month.getDisplayName(TextStyle.SHORT, Locale("uk"))
        val fullLabel = "${nominativeMonthNames[date.monthValue - 1]} ${date.year}"

        val value = rawData.find { it.label == numericLabel }?.value ?: 0f
        ChartPoint(label = shortLabel, value = value, extra = fullLabel)
    }.reversed()
}

fun getChartPointsForWeek(rawData: List<ChartPoint>): List<ChartPoint> {
    val today = LocalDate.now()

    return (0 until 7).map { i ->
        val date = today.minusDays(i.toLong()) // 0 = сьогодні, 6 = шість днів тому
        val weekday = date.dayOfWeek.getDisplayName(TextStyle.SHORT, Locale("uk"))
        val fullDate = "%02d-%02d-%d".format(date.dayOfMonth, date.monthValue, date.year)

        val value = rawData.find { it.label == date.toString() }?.value ?: 0f
        ChartPoint(label = weekday, value = value, extra = "$fullDate")
    }.reversed() // щоб у графіку було зліва → направо
}



