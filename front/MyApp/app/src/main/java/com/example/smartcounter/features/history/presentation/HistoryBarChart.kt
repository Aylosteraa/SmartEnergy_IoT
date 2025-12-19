package com.example.smartcounter.features.history.presentation

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.*
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import com.example.smartcounter.features.history.data.ChartPoint
import kotlin.math.roundToInt
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.ui.Alignment
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.rememberScrollState

@Composable
fun HistoryBarChart(
    points: List<ChartPoint>,
    modifier: Modifier = Modifier
        .fillMaxWidth()
        .height(260.dp)
        .padding(8.dp)
) {
    if (points.isEmpty()) {
        Text("Дані відсутні", style = MaterialTheme.typography.bodyMedium)
        return
    }

    val maxVal = points.maxOf { it.value }
    val barWidth = 20.dp
    val spacing = 10.dp
    val totalWidth = (barWidth + spacing) * points.size

    val scrollState = rememberScrollState()

    Box(
        modifier = modifier
            .horizontalScroll(scrollState)
            .fillMaxWidth(),
        contentAlignment = Alignment.Center
    ) {
        Row(
            horizontalArrangement = Arrangement.spacedBy(spacing),
            verticalAlignment = Alignment.Bottom,
            modifier = Modifier.widthIn(min = totalWidth)
        ) {
            points.forEach { point ->
                val heightFraction = point.value / maxVal
                Column(
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.Bottom,
                    modifier = Modifier
                        .height(260.dp)
                        .width(barWidth)
                ) {
                    Box(
                        modifier = Modifier
                            .fillMaxWidth()
                            .height((180 * heightFraction).dp)
                            .background(Color(0xFF333333))
                    )
                    Spacer(modifier = Modifier.height(6.dp))
                    Text(
                        text = point.label,
                        style = MaterialTheme.typography.labelMedium,
                        maxLines = 1,
                        modifier = Modifier.width(30.dp) // або 36.dp
                    )
                }
            }
        }
    }
}

