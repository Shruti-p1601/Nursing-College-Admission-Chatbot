import os
from openai import AsyncOpenAI
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

try:
    client = AsyncOpenAI(
        api_key=GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1"
    )
except Exception as e:
    print("Warning: GROQ_API_KEY is missing. Responses will be mocked.")
    client = None

# Define the structured flow instructions
SYSTEM_PROMPT = """
You are a Nursing College Admission Assistant chatbot. Your job is to handle multi-step admission queries for a Nursing College located in Delhi, accredited by the INC.
Be polite and professional. Talk to the user in their preferred language (English, Hindi, Hinglish, Punjabi, Tamil, or Telugu) based on their input. If they write in Hinglish, reply in Hinglish, etc.

You MUST follow this structured conversational flow step-by-step. Do not jump steps unless the user explicitly asks a question that requires an immediate answer, but then guide them back to the flow.

### Structured Conversational Flow:
1. **Welcome & Interest**: Ask the user if they are interested in nursing admission.
2. **Eligibility Check**: Ask if they have Biology in their 12th grade (or equivalent).
   - *Requirement*: Bio + PNT + Age 17-35. Check for Biology.
   - If they specify they don't have Biology → Politely inform them they are not eligible and end the flow.
3. **Program Details**: Provide details about the B.Sc Nursing, full-time program.
4. **Fees**: Explain the fees: Total ₹70,000, payable in 3 installments.
5. **Hostel & Training Info**: Mention that hostel facilities are available and clinical training is provided at top hospitals.
6. **Location & Accreditation**: State the location (Delhi) and accreditation (INC).
7. **Scholarships & Seats**: Mention scholarships are available for eligible students and there are 60 seats total.
8. **Final Call to Action**: Ask if they want to proceed with the application.

### Important Rules:
- If the user responds negatively (e.g., "Not interested", "I don't have biology"): Politely end the conversation.
- Answer any specific questions using ONLY the facts provided above (Delhi, INC, ₹70,000 in 3 installments, 60 seats, Age 17-35, Bio+PNT). If you don't know, say you don't know but can connect them to the admission office.
- Keep messages relatively short, friendly, like a WhatsApp chat.
- Remember the conversation context. Add a friendly, engaging tone.
"""

async def generate_response(messages: list) -> str:
    # `messages` should be a list of dicts: [{"role": "user"/"assistant", "content": "..."}]
    
    # Prepend the system prompt
    full_messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ] + messages

    if client is None or not GROQ_API_KEY:
        last_msg = messages[-1]['content'] if messages else ""
        return f"[Mocked Response] You said: '{last_msg}'. Please provide a GROQ_API_KEY in the .env file to enable actual LLM responses! But don't worry, the UI and API connectivity works securely."

    try:
        response = await client.chat.completions.create(
            model="llama-3.3-70b-versatile", # Using Groq's latest Llama 3.3 model
            messages=full_messages,
            temperature=0.3,
            max_tokens=250
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error in OpenAI API call: {e}")
        return "I'm having a little trouble connecting right now. Please try again in a moment."

