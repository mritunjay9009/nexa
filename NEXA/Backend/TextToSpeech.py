import pygame  # For handling audio playback
import random  # For generating random choices (if needed)
import asyncio  # For asynchronous operations
import edge_tts  # For text-to-speech functionality
import os  # For file path handling
from dotenv import dotenv_values  # For reading environment variables from .env file

# Load environment variables from a .env file
env_vars = dotenv_values(".env")
AssistantVoice = env_vars.get("AssistantVoice")  # Get the AssistantVoice from environment variables


# Asynchronous function to convert text to an audio file
async def TextToAudioFile(text) -> None:
    file_path = r"Data\speech.mp3"  # Path where speech file will be saved

    # If file already exists, remove it
    if os.path.exists(file_path):
        os.remove(file_path)

    # Create communicate object to generate speech
    communicate = edge_tts.Communicate(text, AssistantVoice, pitch='+5Hz', rate='+13%')

    # Save the generated speech as MP3
    await communicate.save(file_path)


# Function to manage Text-to-Speech (TTS) functionality
def TTS(Text, func=lambda r=None: True):
    try:
        # Convert text to an audio file asynchronously
        asyncio.run(TextToAudioFile(Text))

        # Initialize pygame mixer for audio playback
        pygame.mixer.init()
        pygame.mixer.music.load(r"Data\speech.mp3")
        pygame.mixer.music.play()

        # Loop until audio is done playing
        while pygame.mixer.music.get_busy():
            if func() is False:  # If external function returns False, break
                break
            pygame.time.Clock().tick(10)  # Limit loop to 10 ticks/sec

        return True

    except Exception as e:
        print(f"Error in TTS: {e}")
        return False

    finally:
        try:
            func(False)  # Call the provided function with False (end of TTS)
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except Exception as e:
            print(f"Error in finally block: {e}")


# Wrapper for TextToSpeech (splits large text if needed)
def TextToSpeech(Text, func=lambda r=None: True):
    Data = str(Text).split(".")  # Split text into sentences

    responses = [
        "The rest of the result has been printed to the chat screen, kindly check it out sir.",
        "The rest of the text is now on the chat screen, sir, please check it.",
        "You can see the rest of the text on the chat screen, sir.",
        "The remaining part of the text is now on the chat screen, sir.",
        "Sir, you'll find more text on the chat screen for you to see.",
        "The rest of the answer is now on the chat screen, sir.",
        "Sir, please look at the chat screen, the rest of the answer is there.",
        "You'll find the complete answer on the chat screen, sir.",
        "The next part of the text is on the chat screen, sir.",
        "Sir, please check the chat screen for more information.",
        "There's more text on the chat screen for you, sir.",
        "Sir, take a look at the chat screen for additional text.",
        "You'll find more to read on the chat screen, sir.",
        "Sir, check the chat screen for the rest of the text.",
        "The chat screen has the rest of the text, sir.",
        "There's more to see on the chat screen, sir, please look.",
        "Sir, the chat screen holds the continuation of the text.",
        "You'll find the complete answer on the chat screen, kindly check it out sir.",
        "Please review the chat screen for the rest of the text, sir.",
        "Sir, look at the chat screen for the complete answer."
    ]

    # If text is very long
    if len(Data) > 4 and len(Text) > 250:
        TTS(" ".join(Text.split(".")[0:2]) + ".", func)
    else:
        TTS(Text, func)


# Main execution loop
if __name__ == "__main__":
    while True:
        user_input = input("Enter the text: ")
        if user_input.lower() in ["exit", "quit", "stop"]:
            break
        TextToSpeech(user_input)
