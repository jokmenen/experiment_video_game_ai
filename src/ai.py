# Send screenshot to AI

import PIL.Image
from langchain_ollama import ChatOllama

from utils.image_utils import create_message_from_image

img = PIL.Image.open("screenshots/screenshot_20251028_183646.png")

model = ChatOllama(
    model="gemma3:4b",
    validate_model_on_init=True,
    temperature=0.8,
    num_predict=256,
)

messages = [
    {
        "role": "system",
        "content": "You are a helpful AI that analyzes screenshots. First tell me if you can see the picture",
    },
    create_message_from_image(
        img, role="user", text_prompt="Tell me what you see in this screenshot."
    ),
]
r = model.invoke(messages)
print(r)

# print(
#     str(
#         create_message_from_image(
#             img,
#             role="user",
#             text_prompt="Analyze this screenshot and provide strategic advice for the next moves in the game.",
#         )
#     )[:500]
# )
