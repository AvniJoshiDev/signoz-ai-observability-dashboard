import time
import random
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("AI-Agent-Monitor")

def simulate_ai_agent():
    print("AI Agent starting...")
    while True:
        if random.random() > 0.2:
            logger.info("Successfully processed AI prompt: 'Generate code snippet'")
        else:
            logger.error("Failed to fetch data from Vector Database (Timeout Exception)")

        time.sleep(3)

if __name__ == "__main__":
    simulate_ai_agent()
  Added AI agent simulation code
