import os
from pathlib import Path
from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq # Import Groq instead of OpenAI

# Load the .env file
load_dotenv()

# -------------------------------------------------
# GROQ IMAGE INFORMATION AGENT
# -------------------------------------------------

# -------------------------------------------------
# GROQ IMAGE INFORMATION AGENT (UPDATED)
# -------------------------------------------------

image_agent = Agent(
    name="Groq Image Agent",
    # Updated to the new Llama 4 Scout model
    model=Groq(id="meta-llama/llama-4-scout-17b-16e-instruct"),
    instructions=[
        "Describe what is visible in the image with high accuracy",
        "Identify objects, action, and text",
        "Explain the context clearly and simply"
    ],
    markdown=True
)

def analyze_image(image_path: str):
    path = Path(image_path)
    
    if not path.exists():
        print(f"❌ Image file not found at: {image_path}")
        return

    print(f"--- Analyzing with Groq: {path.name} ---")
    
    # Groq handles images via their paths in Phidata
    image_agent.print_response(
        "Analyze this image and give detailed information.",
        images=[str(path)] 
    )

if __name__ == "__main__":
    img = r"C:\Users\vyshn\OneDrive\Pictures\avatar.png"
    analyze_image(img)