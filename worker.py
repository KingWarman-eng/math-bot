import asyncio
import schedule
import time
import google.generativeai as genai
from telegram import Bot
from datetime import datetime
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# YOUR CREDENTIALS - COPY FROM IMAGES
TELEGRAM_TOKEN = "8892291194:AAEp19sahxvJdVG3aqFwrYBYCkFfoUu4DhU"
GEMINI_KEY = "AQ.Ab8RN6KqnMsgpWlp3IZYmzWw6cL5FVIUe_vuveDKtGQJ4acKEW"
CHANNEL_ID = "@MatheMachineBot"

# Setup Gemini AI
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-pro')

async def post_daily_quiz():
    """Generate and post quiz"""
    try:
        logger.info("Generating quiz...")
        
        # Generate quiz questions
        prompt = """
        Create 5 math quiz questions for high school students.
        Topics: algebra, geometry, and calculus.
        Include answers and explanations.
        Format:
        Q1: [question]
        A) [option]
        B) [option]
        C) [option]
        D) [option]
        Answer: [correct letter]
        Explanation: [explanation]
        """
        
        response = model.generate_content(prompt)
        quiz_text = response.text
        
        # Create message
        today = datetime.now().strftime("%B %d, %Y")
        message = f"📚 **Daily Math Quiz - {today}**\n\n"
        message += quiz_text
        message += "\n\n🔗 More at [mathemachine.site](https://mathemachine.site)"
        
        # Send to Telegram
        bot = Bot(token=TELEGRAM_TOKEN)
        await bot.send_message(
            chat_id=CHANNEL_ID,
            text=message,
            parse_mode='Markdown',
            disable_web_page_preview=True
        )
        
        logger.info("✅ Quiz posted successfully!")
        return True
        
    except Exception as e:
        logger.error(f"❌ Error: {e}")
        return False

async def run_scheduler():
    """Run the scheduler"""
    # Schedule daily at 8:00 AM (change time if needed)
    schedule.every().day.at("08:00").do(
        lambda: asyncio.create_task(post_daily_quiz())
    )
    
    # Post immediately for testing
    logger.info("Posting test quiz...")
    await post_daily_quiz()
    
    logger.info("⏰ Bot running! Will post daily at 8:00 AM")
    
    # Keep running
    while True:
        schedule.run_pending()
        await asyncio.sleep(60)  # Check every minute

if __name__ == "__main__":
    logger.info("🚀 Starting Math Quiz Bot on Render...")
    asyncio.run(run_scheduler())