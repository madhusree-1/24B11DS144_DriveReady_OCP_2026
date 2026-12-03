
import os
import json
import asyncio
import smtplib
import gspread

from dotenv import load_dotenv
from groq import Groq
from email.message import EmailMessage

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GMAIL_ADDRESS = os.getenv("GMAIL_ADDRESS")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")
GOOGLE_SHEET_ID = os.getenv("GOOGLE_SHEET_ID")

client = Groq(api_key=GROQ_API_KEY)


# ---------------- GOOGLE SHEETS ----------------

def save_event(data):
    gc = gspread.service_account(filename="credentials.json")
    sheet = gc.open_by_key(GOOGLE_SHEET_ID).sheet1

    sheet.append_row([
        data["event"],
        data["guests"],
        data["budget"],
        data["date"],
        "Planned"
    ])


# ---------------- GMAIL ----------------

def send_email(data):
    msg = EmailMessage()

    msg["Subject"] = "Utsav Copilot - Event Confirmation"
    msg["From"] = GMAIL_ADDRESS
    msg["To"] = data["email"]

    msg.set_content(f"""
Hello!

Your event has been saved successfully!

Event: {data['event']}
Guests: {data['guests']}
Budget: Rs. {data['budget']}
Date: {data['date']}

Thank you for using Utsav Copilot!

Your AI Event Planning Assistant.
""")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
        server.send_message(msg)


# ---------------- START ----------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()

    await update.message.reply_text(
        "🎉 Welcome to Utsav Copilot!\n\n"
        "I am your AI Event Planning Assistant.\n\n"
        "Tell me your event idea, guests and budget. "
        "I'll help you plan everything!"
    )


# ---------------- MAIN AI WORKFLOW ----------------

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_message = update.message.text.strip()

    # Check approval
    if context.user_data.get("awaiting_approval"):

        if user_message.lower() in ["yes", "yes save", "confirm", "ok", "okay"]:
            data = context.user_data.get("pending_event")

            try:
                await asyncio.to_thread(save_event, data)
                await asyncio.to_thread(send_email, data)

                context.user_data["awaiting_approval"] = False
                context.user_data["pending_event"] = None

                await update.message.reply_text(
                    "🎉 Event successfully confirmed!\n\n"
                    "✅ Saved to Google Sheets\n"
                    "📧 Confirmation email sent to " + data["email"]
                )

            except Exception as e:
                print("SAVE ERROR:", str(e))
                await update.message.reply_text(
                    "Event could not be saved. Please check the terminal error."
                )

            return

        if user_message.lower() in ["no", "cancel", "don't save", "dont save"]:
            context.user_data["awaiting_approval"] = False
            context.user_data["pending_event"] = None

            await update.message.reply_text(
                "No problem! Your event was not saved. "
                "We can continue planning."
            )
            return

    if "history" not in context.user_data:
        context.user_data["history"] = []

    if "event_data" not in context.user_data:
        context.user_data["event_data"] = {
            "event": "",
            "guests": None,
            "budget": None,
            "date": "",
            "email": ""
        }

    history = context.user_data["history"]
    old_data = context.user_data["event_data"]

    system_prompt = f"""
You are Utsav Copilot, an intelligent AI event planner.

Your job:
1. Understand the user's event requirements.
2. Extract event name, guests, budget, date and email.
3. Remember previously provided information.
4. Generate practical event plans with budget breakdowns.
5. Ask for missing information.
6. Once all five details are available, show the plan and ask:
   "Would you like me to save this event and send a confirmation email?"

CURRENT EVENT DETAILS:
{json.dumps(old_data)}

IMPORTANT:
- Never invent missing event details.
- Keep previously collected details unless the user changes them.
- Ask for missing details naturally.
- Email is required for sending confirmation.
- Do not claim that an event is saved before approval.
- Only set ready_to_save to true when all five fields are available.
- Date should be a clear date, preferably YYYY-MM-DD.
- Guests must be a positive integer.
- Budget must be a positive number.

Return ONLY valid JSON in this exact structure:
{{
  "reply": "Your natural conversational response to the user",
  "event_data": {{
    "event": "event name or empty string",
    "guests": null,
    "budget": null,
    "date": "date or empty string",
    "email": "email or empty string"
  }},
  "ready_to_save": false
}}
"""

    messages = [
        {"role": "system", "content": system_prompt}
    ]

    messages.extend(history[-10:])
    messages.append({"role": "user", "content": user_message})

    try:
        response = await asyncio.to_thread(
            lambda: client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                response_format={"type": "json_object"}
            )
        )

        result = json.loads(response.choices[0].message.content)

        ai_reply = result["reply"]
        event_data = result["event_data"]

        context.user_data["event_data"] = event_data

        history.append({"role": "user", "content": user_message})
        history.append({"role": "assistant", "content": ai_reply})

        if len(history) > 20:
            context.user_data["history"] = history[-20:]

        await update.message.reply_text(ai_reply)

        if result.get("ready_to_save") is True:
            context.user_data["pending_event"] = event_data
            context.user_data["awaiting_approval"] = True

    except Exception as e:
        print("AI ERROR:", str(e))
        await update.message.reply_text(
            "Sorry! Something went wrong. Please try again."
        )


# ---------------- MAIN ----------------

def main():

    required = [
        TELEGRAM_BOT_TOKEN,
        GROQ_API_KEY,
        GMAIL_ADDRESS,
        GMAIL_APP_PASSWORD,
        GOOGLE_SHEET_ID
    ]

    if not all(required):
        raise ValueError("Missing credentials in .env")

    app = Application.builder().token(
        TELEGRAM_BOT_TOKEN
    ).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message
        )
    )

    print("Utsav Copilot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()
