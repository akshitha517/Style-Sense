from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from huggingface_hub import InferenceClient
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = FastAPI(
    title="Fashion AI API",
    description="Backend for Generative AI Fashion Recommendations — Style Sense"
)

class UserRequest(BaseModel):
    prompt: str

# Retrieve the Hugging Face API key
HF_API_KEY = os.getenv("HUGGINGFACE_API_KEY")

# Model: Qwen2.5-7B-Instruct — reliably free on HF Serverless API, excellent performance
MODEL_ID = "Qwen/Qwen2.5-7B-Instruct"
SYSTEM_PROMPT = (
    "You are a professional, high-end fashion stylist with expertise in global trends. "
    "When the user describes an occasion, season, mood, or style goal, you provide a complete, "
    "stylish, and well-structured outfit recommendation. Always format your response with clear "
    "sections using bullet points for: 👕 Top, 👖 Bottom, 👟 Footwear, 👜 Accessories, and 💡 Style Tip. "
    "Be specific about colors, fabrics, and brands where helpful. Keep the tone friendly and inspiring."
)


def generate_recommendation(user_prompt: str) -> str:
    if not HF_API_KEY or HF_API_KEY.strip() in ("", "your_huggingface_api_key_here"):
        raise HTTPException(
            status_code=500,
            detail="Valid HUGGINGFACE_API_KEY not found. Please set it in the .env file."
        )

    try:
        client = InferenceClient(model=MODEL_ID, token=HF_API_KEY)

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": f"Suggest a complete outfit for: {user_prompt}"
            }
        ]

        response = client.chat_completion(
            messages=messages,
            max_tokens=400,
            temperature=0.75,
        )

        result = response.choices[0].message.content.strip()
        return result

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Hugging Face API Error: {str(e)}"
        )


@app.get("/")
def root():
    return {"status": "Style Sense API is running 🎉", "model": MODEL_ID}


@app.post("/recommend")
def get_recommendation(request: UserRequest):
    if not request.prompt or not request.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty.")
    recommendation = generate_recommendation(request.prompt.strip())
    return {"recommendation": recommendation}
