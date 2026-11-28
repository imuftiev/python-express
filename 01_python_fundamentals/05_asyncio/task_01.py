import asyncio
import datetime


async def get_connection() -> None:
    print('Подключаюсь к Базе Данных...')
    await asyncio.sleep(10)
    print('Подключился!')


async def get_request() -> None:
    print('Делаю запрос на url-адрес...')
    await asyncio.sleep(10)
    print('Получил ответ!')


async def main():
    start_time = datetime.datetime.now()
    connection =  asyncio.create_task(get_connection())
    request =  asyncio.create_task(get_request())
    await connection
    await request
    print(f'Итоговое время выполнения: {datetime.datetime.now() - start_time}')


asyncio.run(main())