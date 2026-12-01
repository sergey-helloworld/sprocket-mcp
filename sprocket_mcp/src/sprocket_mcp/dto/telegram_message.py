from dataclasses import dataclass, asdict
from typing import Any
import json

@dataclass
class TelegramMessage:
    channel_chat_created: bool
    delete_chat_photo: bool
    group_chat_created: bool
    supergroup_chat_created: bool
    text: str
    date: int
    message_id: int
    from_user: dict[str, Any]

    def to_json(self) -> str:
        return json.dumps(asdict(self))