package com.example.smartcounter.features.navigation

import androidx.compose.runtime.*
import androidx.navigation.NavHostController
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import com.example.smartcounter.features.auth.presentation.AuthViewModel
import com.example.smartcounter.features.auth.presentation.LoginScreen
import com.example.smartcounter.features.auth.presentation.RegisterScreen
import com.example.smartcounter.features.home.presentation.HomeScreen
import com.example.smartcounter.features.history.presentation.HistoryScreen
import com.example.smartcounter.features.notification.presentation.NotificationScreen
import com.example.smartcounter.features.profile.presentation.ProfileScreen
import androidx.compose.ui.Modifier
import com.example.smartcounter.features.history.presentation.ChartScreen


sealed class Screen(val route: String) {
    object Login : Screen("login")
    object Register : Screen("register")
    object Home : Screen("home")
    object History : Screen("history")
    object Charts : Screen("charts")
    object Notification : Screen("notification")
    object Profile : Screen("profile")
}

@Composable
fun AppNavGraph(
    navController: NavHostController,
    isAuthenticated: Boolean?, // <-- nullable!
    authViewModel: AuthViewModel,
    modifier: Modifier = Modifier
) {
    if (isAuthenticated == null) {
        return
    }


    val startDestination = if (isAuthenticated) Screen.Home.route else Screen.Login.route

    NavHost(navController = navController, startDestination = startDestination) {

        composable(Screen.Login.route) {
            LoginScreen(
                viewModel = authViewModel,
                navController = navController,
                onSuccess = {
                    navController.navigate(Screen.Home.route) {
                        popUpTo(Screen.Login.route) { inclusive = true }
                    }
                }
            )
        }

        composable(Screen.Register.route) {
            RegisterScreen(
                viewModel = authViewModel,
                navController = navController,
                onSuccess = {
                    navController.navigate(Screen.Home.route) {
                        popUpTo(Screen.Register.route) { inclusive = true }
                    }
                }
            )
        }

        composable(Screen.Home.route) {
            HomeScreen()
        }

        composable(Screen.History.route) {
            HistoryScreen()
        }

        composable(Screen.Charts.route) {
            ChartScreen()
        }

        composable(Screen.Notification.route) {
            NotificationScreen(1)
        }

        composable(Screen.Profile.route) {
            ProfileScreen(viewModel = authViewModel, navController = navController)
        }
    }
}
