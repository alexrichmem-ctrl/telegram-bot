from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Menu"),
            KeyboardButton(text="About us"),
            KeyboardButton(text="Contacts")
        ],
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)

# Optional: If you want to use inline buttons later
product_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Добавить в корзину", callback_data="add_to_cart"),
        ]
    ]
)