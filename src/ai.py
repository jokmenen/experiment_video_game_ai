# Send screenshot to AI

import time

import PIL.Image
from langchain_ollama import ChatOllama

from screenshotter import get_screenshot
from utils.image_utils import create_message_from_image

model = ChatOllama(
    model="gemma3:4b",
    validate_model_on_init=True,
    temperature=0.8,
    num_predict=256,
)

while True:
    messages = [
        {
            "role": "system",
            "content": "You are playing this game. Tell the game what you want to do next based on the screenshot provided. There is no other user, you make the decisions.",
        },
        create_message_from_image(
            get_screenshot(), role="user", text_prompt="What do you want to do next?."
        ),
    ]
    r = model.invoke(messages)
    print(r.content)
    input("Press Enter to continue...")

# print(
#     str(
#         create_message_from_image(
#             img,
#             role="user",
#             text_prompt="Analyze this screenshot and provide strategic advice for the next moves in the game.",
#         )
#     )[:500]
# )
