package com.example.smartcounter.features.profile.data

import retrofit2.http.*

interface MeterApi {
    @GET("meters/userlist")
    suspend fun getUserMeters(
        @Header("Authorization") token: String
    ): List<Meter>

    @POST("meters/add")
    suspend fun addMeterToUser(
        @Header("Authorization") token: String,
        @Body request: AddMeterRequest
    ): Meter

    @PATCH("meters/{id}/solar-panel")
    suspend fun updateSolarPanel(
        @Header("Authorization") token: String,
        @Path("id") meterId: Int,
        @Body request: UpdateSolarPanelRequest
    ): Meter

}

data class Meter(
    val id: Int,
    val serial_number: String,
    val district: String,
    val area: String,
    val city: String,
    val street: String,
    val house_num: String,
    val appartment_num: String?,
    val has_solar_panel: Boolean
)

data class AddMeterRequest(val serial_number: String)

data class UpdateSolarPanelRequest(
    val has_solar_panel: Boolean
)

