package com.example.smartcounter.features.notification.presentation

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.smartcounter.features.notification.data.Message
import com.example.smartcounter.features.notification.data.MessageRepository
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.launch

class MessageViewModel(
    private val repository: MessageRepository
) : ViewModel() {

    private val _messages = MutableStateFlow<List<Message>>(emptyList())
    val messages: StateFlow<List<Message>> = _messages

    private val _isLoading = MutableStateFlow(true)
    val isLoading: StateFlow<Boolean> = _isLoading

    var userId: Int = -1
        private set

    fun loadMessages(userId: Int) {
        this.userId = userId
        _isLoading.value = true
        viewModelScope.launch {
            _messages.value = repository.getUserMessages(userId)
            _isLoading.value = false
        }
    }

    fun deleteMessage(messageId: Int) {
        viewModelScope.launch {
            repository.deleteMessage(messageId)
            _messages.value = repository.getUserMessages(userId)
        }
    }
}
