package com.example.smartcounter.features.navigation

import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.ui.graphics.vector.ImageVector

sealed class BottomNavItem(
    val route: String,
    val icon: ImageVector,
    val label: String
) {
    object Home : BottomNavItem("home", Icons.Default.Home, "Головна")
    object History : BottomNavItem("history", Icons.Filled.AccessTime, "Історія")
    object Charts : BottomNavItem("charts", Icons.Filled.InsertChart, "Графіки")
    object Notification : BottomNavItem("notification", Icons.Default.Notifications, "Сповіщення")
    object Profile : BottomNavItem("profile", Icons.Default.Person, "Профіль")
}
