from aiogram import Bot, Dispatcher, F
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.state import State,StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
import asyncio
from kb import kb
#импотрирова
bot = Bot(
    token='8415778359:AAELPrwutXjrTLA7nkX6qutqt0dfiLyAO4Y',
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)



dp = Dispatcher()


waiting_for_age = {}



class Form(StatesGroup):
    name=State()
    age=State()
    movie=State()




@dp.message(Command("clear"))
async def clear(message: Message,state:FSMContext):
    await state.clear()
    await message.answer("стоп")



@dp.message(Command("form"))
async def form_FSM(message:Message,state:FSMContext):
    await message.answer("привет введи свое имя ")
    await state.set_state(Form.name)



@dp.message(Form.name)
async def name_FSM(message:Message,state:FSMContext):
    await message.answer("теперь введи свой возраст")
    await state.update_data(name=message.text)
    await state.set_state(Form.age)




@dp.message(Form.age)
async def age_FSM(message:Message,state:FSMContext):
    await message.answer("какой у тебя любимый фильм")
    await state.update_data(age=message.text)
    await state.set_state(Form.movie)



@dp.message(Form.movie)
async def movie_FSM(message:Message,state:FSMContext):
    await message.answer("ты выполнил форму")
    await state.update_data(movie=message.text)
    data=state.get_data()
    await state.clear()




@dp.message(Command("start"))
async def start(message: Message):
    user_id = message.from_user.id
    if user_id in waiting_for_age:
        waiting_for_age[user_id] = False
    await message.answer("Выбери одну из опций ниже👇 :", reply_markup=kb)




@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer("Извини, я ничем не могу тебе помочь.")




@dp.message(Command("admin"))
async def admin(message: Message):
    await message.answer("введите пароль")




@dp.message(F.text == "qwerat")
async def qwerat(message: Message):
    await message.answer("вы в понели админов")




@dp.message(Command("answer"))
async def ask_age(message: Message):
    user_id = message.from_user.id
    waiting_for_age[user_id] = True
    await message.answer("Сколько тебе лет?")




@dp.message(F.text == "About us")
async def about_us(message: Message):
    await message.answer("У нашей компании нету денег!")





@dp.message(F.text == "Menu")
async def menu(message: Message):
    await message.answer("Вот твое меню!")




@dp.message(F.text)
async def check_age(message: Message):
    user_id = message.from_user.id
    
    if user_id in waiting_for_age and waiting_for_age[user_id]:
        if message.text.isdigit():
            age = int(message.text)
            waiting_for_age[user_id] = False
            
            if age <= 18:
                await message.answer("Хорошо, спасибо за ответ!")
            else:
                await message.answer("Тебе не обязательно находиться здесь!")


                

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
