from pyrogram import Client

class BotManager:
    def __init__(self):
        self.bots = {}

    def start_bot(self, userbot):
        if userbot.id in self.bots:
            print(f"Bot {userbot.name} is already running.")
            return

        app = Client(userbot.session_name, api_id=userbot.api_id, api_hash=userbot.api_hash)

        async def run():
            await app.start()
            self.bots[userbot.id] = app
            print(f"Bot {userbot.name} started.")

            await app.idle()  # Ожидание сигналов завершения

            await app.stop()
            del self.bots[userbot.id]
            print(f"Bot {userbot.name} stopped.")

        asyncio.run(run())