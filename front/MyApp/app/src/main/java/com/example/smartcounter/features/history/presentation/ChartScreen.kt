package com.example.smartcounter.features.history.presentation

import android.graphics.Color
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.compose.ui.viewinterop.AndroidView
import com.example.smartcounter.features.history.data.ChartPoint
import com.github.mikephil.charting.charts.LineChart
import com.github.mikephil.charting.components.Description
import com.github.mikephil.charting.data.Entry
import com.github.mikephil.charting.data.LineData
import com.github.mikephil.charting.data.LineDataSet
import org.koin.androidx.compose.koinViewModel
import com.github.mikephil.charting.formatter.IndexAxisValueFormatter
import androidx.compose.foundation.verticalScroll
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.layout.asPaddingValues

@Composable
fun ChartScreen(viewModel: HistoryViewModel = koinViewModel()) {
    val hourlyData by viewModel.hourlyAvg.collectAsState()
    val dayOfWeekData by viewModel.dayOfWeekAvg.collectAsState()
    val hourMessage by viewModel.hourMessage.collectAsState()
    val weekMessage by viewModel.weekMessage.collectAsState()
    var selectedPeriod by remember { mutableStateOf("week") }

    val comparisonWeek by viewModel.weekComparison.collectAsState()
    val comparisonMonth by viewModel.monthComparison.collectAsState()
    val comparisonYear by viewModel.yearComparison.collectAsState()

    LaunchedEffect(selectedPeriod) {
        viewModel.fetchAvgHour()
        viewModel.fetchAvgDayOfWeek()
        when (selectedPeriod) {
            "week" -> viewModel.fetchWeekComparison()
            "month" -> viewModel.fetchMonthComparison()
            "year" -> viewModel.fetchYearComparison()
        }
    }

    val hourlyEntries = remember(hourlyData) {
        hourlyData.mapIndexed { index, point ->
            Entry(index.toFloat(), point.value)
        }
    }

    val hourlyLabels = remember(dayOfWeekData) {
        hourlyData.map { it.label } // <- дні тижня
    }

    val dayOfWeekLabels = listOf("Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Нд")

    val dayOfWeekEntries = remember(dayOfWeekData) {
        dayOfWeekData.mapIndexed { index, point ->
            Entry(index.toFloat(), point.value)
        }
    }

    Scaffold {
        Column(
            modifier = Modifier
                .padding(it)
                .verticalScroll(rememberScrollState())
                .fillMaxSize()
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(24.dp)

        ) {
            Spacer(Modifier.height(100.dp))

            when (selectedPeriod) {
                "week" -> comparisonWeek?.let { (current, previous) ->
                    DrawCompareChart(current, previous, "Поточний тиждень", "Попередній тиждень")
                }
                "month" -> comparisonMonth?.let { (current, previous) ->
                    DrawCompareChart(current, previous, "Поточний місяць", "Попередній місяць")
                }
                "year" -> comparisonYear?.let { (current, previous) ->
                    DrawCompareChart(current, previous, "Поточний рік", "Попередній рік")
                }
                else -> comparisonWeek?.let { (current, previous) ->
                    DrawCompareChart(current, previous, "Поточний тиждень", "Попередній тиждень")
                }
            } ?: Text("Завантаження або помилка...")

            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(vertical = 8.dp),
                horizontalArrangement = Arrangement.spacedBy(8.dp)
            ) {
                val buttonModifier = Modifier.weight(1f)
                val selectedColors = ButtonDefaults.buttonColors(
                    containerColor = androidx.compose.ui.graphics.Color.Black,
                    contentColor = androidx.compose.ui.graphics.Color.White
                )

                val unselectedColors = ButtonDefaults.buttonColors(
                    containerColor = androidx.compose.ui.graphics.Color.LightGray,
                    contentColor = androidx.compose.ui.graphics.Color.DarkGray
                )

                Button(
                    onClick = { selectedPeriod = "week" },
                    colors = if (selectedPeriod == "week") selectedColors else unselectedColors,
                    modifier = buttonModifier
                ) {
                    Text("Тиждень")
                }

                Button(
                    onClick = { selectedPeriod = "month" },
                    colors = if (selectedPeriod == "month") selectedColors else unselectedColors,
                    modifier = buttonModifier
                ) {
                    Text("Місяць")
                }

                Button(
                    onClick = { selectedPeriod = "year" },
                    colors = if (selectedPeriod == "year") selectedColors else unselectedColors,
                    modifier = buttonModifier
                ) {
                    Text("Рік")
                }
            }

            Text("Споживання по годинам", style = MaterialTheme.typography.titleLarge)

            LineChartView(entries = hourlyEntries, labels = hourlyLabels)

            hourMessage?.let {
                Text(
                    text = it,
                    style = MaterialTheme.typography.bodyMedium,
                    modifier = Modifier.padding(top = 8.dp)
                )
            }
            Text("Споживання за днями тижня", style = MaterialTheme.typography.titleLarge)
            LineChartView(entries = dayOfWeekEntries, labels = dayOfWeekLabels)

            weekMessage?.let {
                Text(
                    text = it,
                    style = MaterialTheme.typography.bodyMedium,
                    modifier = Modifier.padding(top = 8.dp)
                )
            }

        }
        Spacer(modifier = Modifier.height(WindowInsets.navigationBars.asPaddingValues().calculateBottomPadding() + 100.dp))
    }
}

@Composable
fun DrawCompareChart(
    current: List<ChartPoint>,
    previous: List<ChartPoint>,
    label1: String,
    label2: String
) {
    val entries1 = current.mapIndexed { i, p -> Entry(i.toFloat(), p.value) }
    val entries2 = previous.mapIndexed { i, p -> Entry(i.toFloat(), p.value) }
    val labels = current.map { it.label }

    LineChartViewTwoLines(
        entries1 = entries1,
        entries2 = entries2,
        label1 = label1,
        label2 = label2,
        labels = labels
    )
}

@Composable
fun LineChartView(
    entries: List<Entry>,
    labels: List<String>
) {
    AndroidView(
        factory = { context ->
            LineChart(context).apply {
                val dataSet = LineDataSet(entries, "Споживання (кВт·год)").apply {
                    color = android.graphics.Color.BLACK
                    setDrawValues(false)
                    setDrawFilled(false)
                    setDrawCircles(true)
                    setCircleColor(android.graphics.Color.BLACK)
                    lineWidth = 2f
                }

                this.data = LineData(dataSet)
                this.description = Description().apply { text = "" }
                this.axisRight.isEnabled = false

                this.xAxis.valueFormatter = IndexAxisValueFormatter(labels)
                this.xAxis.granularity = 1f
                this.xAxis.setDrawGridLines(false)

                this.invalidate()
            }
        },
        modifier = Modifier
            .fillMaxWidth()
            .height(300.dp)
    )
}

@Composable
fun LineChartViewTwoLines(
    entries1: List<Entry>,
    entries2: List<Entry>,
    label1: String,
    label2: String,
    labels: List<String>
) {
    AndroidView(
        factory = { context ->
            LineChart(context).apply {
                val dataSet1 = LineDataSet(entries1, label1).apply {
                    color = android.graphics.Color.BLACK
                    setDrawValues(false)
                    setDrawFilled(false)
                    setDrawCircles(true)
                    setCircleColor(android.graphics.Color.BLACK)
                    lineWidth = 2f
                }

                val dataSet2 = LineDataSet(entries2, label2).apply {
                    color = android.graphics.Color.RED
                    setDrawValues(false)
                    setDrawFilled(false)
                    setDrawCircles(true)
                    setCircleColor(android.graphics.Color.RED)
                    lineWidth = 2f
                }

                this.data = LineData(dataSet1, dataSet2)
                this.description = Description().apply { text = "" }
                this.axisRight.isEnabled = false
                this.xAxis.valueFormatter = IndexAxisValueFormatter(labels)
                this.xAxis.granularity = 1f
                this.xAxis.labelRotationAngle = 0f
                this.xAxis.setDrawGridLines(false)
                this.invalidate()
            }
        },
        modifier = Modifier
            .fillMaxWidth()
            .height(300.dp)
    )
}

