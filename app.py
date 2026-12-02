import aiohttp
async def get_json(url):
    # Создаём асинхронную сессию (клиент) для HTTP-запросов
    async with aiohttp.ClientSession() as session:
        # Отправляем GET-запрос по указанному URL
        async with session.get(url) as response:
            # сервер 200
            if response.status == 200:
                # Читаем тело ответа и достаем его из формата JSON
                data = await response.json()
                # Возвращаем  фигню из джсона
                return data
            else:
                # Если статус не 200 то вернется нон
                return None