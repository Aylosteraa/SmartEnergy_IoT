package com.example.smartcounter

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.material3.MaterialTheme
import com.example.smartcounter.features.MainScreen
import com.example.smartcounter.ui.theme.SmartCounterTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            SmartCounterTheme {
                MainScreen()
            }
        }
    }
}