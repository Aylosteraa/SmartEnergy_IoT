package com.example.smartcounter.features.home.data

import com.example.smartcounter.features.home.data.*

class EnergyRepositoryImpl(
    private val api: EnergyApi
) : EnergyRepository {

    override suspend fun incrementEnergy(meterId: Int): Double {
        return api.incrementEnergy(meterId).total_kWh
    }

    override suspend fun saveEnergy(meterId: Int) {
        api.saveEnergy(meterId)
    }
}

interface EnergyRepository {
    suspend fun incrementEnergy(meterId: Int): Double
    suspend fun saveEnergy(meterId: Int)
}


class HomeMeterRepositoryImpl(
    private val api: HomeMeterApi
) : HomeMeterRepository {

    override suspend fun getMeter(id: Int): HomeMeterResponse {
        return api.getMeter(id)
    }
}

interface HomeMeterRepository {
    suspend fun getMeter(id: Int): HomeMeterResponse
}
