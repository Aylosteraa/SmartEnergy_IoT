package com.example.smartcounter.features.notification.data

import retrofit2.http.*

interface MessageApiService {
    @GET("/messages/user/{user_id}")
    suspend fun getUserMessages(@Path("user_id") userId: Int): List<Message>

    @DELETE("/messages/{message_id}")
    suspend fun deleteMessage(@Path("message_id") messageId: Int): Message
}

data class Message(
    val id: Int,
    val userId: Int,
    val content: String,
    val created_at: String
)