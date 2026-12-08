from typing import Any
from ..dto.telegram_message import TelegramMessage
from ..repositories.telegram_chat_history_repository import TelegramChatHistoryRepository

class TelegramChatHistory:
    def __init__(self, chat_history_repository: TelegramChatHistoryRepository) -> None:
        self.chat_history_repository = chat_history_repository

    def get_by_chat_id(
        self, 
        bot_id: str, 
        chat_id: int, 
        offset_from: int = -10, 
        offset_to: int = -1
    ) -> list[dict[str, Any]]:
        return self.chat_history_repository.get_by_chat_id_as_dict(
            bot_id,
            chat_id,
            offset_from,
            offset_to,
        )

    def store(self, bot_id: str, chat_id: int, messages: list[TelegramMessage]) -> int:
        return self.chat_history_repository.store(bot_id, chat_id, messages)