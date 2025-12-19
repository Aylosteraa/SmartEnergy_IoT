package com.example.smartcounter.features.notification.data


class MessageRepository(
    private val api: MessageApiService
) {
    suspend fun getUserMessages(userId: Int): List<Message> {
        return api.getUserMessages(userId)
    }

    suspend fun deleteMessage(messageId: Int) {
        api.deleteMessage(messageId)
    }
}
