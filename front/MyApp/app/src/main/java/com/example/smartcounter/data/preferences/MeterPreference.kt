package com.example.smartcounter.data.preferences

import android.content.Context
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

class MeterPreferences(private val context: Context) {

    private val Context.dataStore by preferencesDataStore(name = "meter_prefs")
    private val SELECTED_METER_ID = intPreferencesKey("selected_meter_id")

    val selectedMeterId: Flow<Int?> = context.dataStore.data
        .map { prefs -> prefs[SELECTED_METER_ID] }

    suspend fun saveSelectedMeterId(id: Int) {
        context.dataStore.edit { prefs ->
            prefs[SELECTED_METER_ID] = id
        }
    }
}

