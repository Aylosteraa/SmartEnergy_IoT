package com.example.smartcounter.features.home.data

import retrofit2.http.*

interface EnergyApi {
    @POST("energy/increment/{id}")
    suspend fun incrementEnergy(@Path("id") id: Int = 2): EnergyDto

    @POST("energy/save/{id}")
    suspend fun saveEnergy(@Path("id") id: Int = 2): SaveResponse
}

interface HomeMeterApi {
    @GET("meters/{id}")
    suspend fun getMeter(@Path("id") id: Int = 2): HomeMeterResponse
}


data class EnergyDto(
    val total_kWh: Double
)

data class SaveResponse(
    val status: String,
    val diff_kWh: Double,
    val total_kWh: Double
)

data class HomeMeterResponse(
    val serial_number: String,
    val district: String,
    val area: String,
    val city: String,
    val street: String,
    val house_num: String,
    val appartment_num: String?
)


