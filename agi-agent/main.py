import os
import asyncio
from bot import start_bot
from cognitive_core.consciousness import Consciousness

async def main():
    print("Initializing AGI Core...")

    # Initialize Core Components
    conscious = Consciousness()

    # Start telegram bot dashboard in the background
    print("Starting Telegram Dashboard...")
    bot_task = asyncio.create_task(start_bot())

    # Main Agent Loop
    print("Agent is now running in the background...")
    try:
        while True:
            await conscious.tick()
            await asyncio.sleep(1) # Sleep to prevent high CPU usage in idle
    except KeyboardInterrupt:
        print("Shutting down AGI Core...")

if __name__ == "__main__":
    asyncio.run(main())
