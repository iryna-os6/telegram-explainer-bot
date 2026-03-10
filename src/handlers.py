from __future__ import annotations

from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from .explainer_client import explain

router = Router()


@router.message(CommandStart())
async def start(message: Message) -> None:
    await message.answer(
        "Привіт! Надішли мені тему, яка цікавить (наприклад: «Фотосинтез»), "
        "і я поверну коротке пояснення простими словами."
    )


@router.message(F.text)
async def handle_topic(message: Message) -> None:
    topic = (message.text or "").strip()
    if not topic:
        await message.answer("Надішли, будь ласка, тему текстом (1–2 слова або речення).")
        return

    response = explain(topic)
    await message.answer(response)

