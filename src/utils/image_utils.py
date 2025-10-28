import base64
from io import BytesIO


def base64_encode_image(img):
    # Convert to base64
    buffered = BytesIO()
    img.save(buffered, format="PNG")  # or "JPEG", "WEBP", etc.
    return base64.b64encode(buffered.getvalue()).decode("utf-8")


def create_message_from_image(image, role="user", text_prompt=""):
    text_content = {"type": "text", "text": text_prompt} if text_prompt else None
    # For Claude API messages, you'd use it like:
    return {
        "role": role,
        "content": [
            text_content,
            {
                "type": "image_url",
                "image_url": f"data:image/jpeg;base64,{base64_encode_image(image)}",
            },
        ],
    }
