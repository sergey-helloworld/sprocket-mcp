from typing import Final, Any
from redis import Redis
import json
from ..dto.telegram_message import TelegramMessage

class TelegramChatHistoryRepository:
    REDIS_PREFIX: Final[str] = "telegram-chat-history"

    def __init__(self, redis_client: Redis) -> None:
        self.redis_client = redis_client

    def get_by_chat_id_as_dict(
        self, 
        bot_id: str, 
        chat_id: int, 
        offset_from: int = -10, 
        offset_to: int = -1
    ) -> list[dict[str, Any]]:
        history = self.redis_client.zrange(
            f"{self.REDIS_PREFIX}-{bot_id}-{chat_id}", 
            offset_from,
            offset_to
        )

        return [json.loads(h) for h in history]

    def store(self, bot_id: str, chat_id: int, messages: list[TelegramMessage]) -> int:
        members = {m.to_json(): m.message_id for m in messages}
        
        return self.redis_client.zadd(f"{self.REDIS_PREFIX}-{bot_id}-{chat_id}", members)