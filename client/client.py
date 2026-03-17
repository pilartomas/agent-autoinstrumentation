import asyncio
from uuid import uuid4

import httpx

from a2a.client.card_resolver import A2ACardResolver
from a2a.client.client import ClientConfig
from a2a.client.client_factory import ClientFactory
from a2a.types import Message, TextPart

AGENT_URL = "http://localhost:8000"


async def main():
    async with httpx.AsyncClient(timeout=30) as httpx_client:
        # Step 1: Fetch agent card
        resolver = A2ACardResolver(httpx_client=httpx_client, base_url=AGENT_URL)
        agent_card = await resolver.get_agent_card()

        # Step 2: Create client via factory
        config = ClientConfig(httpx_client=httpx_client, streaming=True)
        factory = ClientFactory(config)
        client = factory.create(agent_card)

        # Step 3: Send message
        message = Message(
            role="user",
            message_id=uuid4().hex,
            parts=[TextPart(text="Ask me a trivia question")],
        )

        async for event in client.send_message(message):
            print(event)


if __name__ == "__main__":
    asyncio.run(main())
