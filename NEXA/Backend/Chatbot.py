# from groq import Groq  # Importing the Groq library to use its API.
# from json import load, dump  # Functions to read and write JSON files.
# import datetime  # For real-time date and time information.
# from dotenv import dotenv_values  # To read environment variables from a .env file.

# # Load environment variables
# env_vars = dotenv_values(".env")
# Username = env_vars.get("Username")
# Assistantname = env_vars.get("Assistantname")
# GroqAPIKey = env_vars.get("GroqAPIKey")

# # Initialize Groq client
# client = Groq(api_key=GroqAPIKey)

# # Initialize chat messages list
# messages = []

# # Define system message
# System = f"""Hello, I am {Username}, You are a very accurate and advanced AI chatbot named {Assistantname} which also has real-time up-to-date information from the internet.
# *** Do not tell time until I ask, do not talk too much, just answer the question.***
# *** Reply in only English, even if the question is in Hindi, reply in English.***
# *** Do not provide notes in the output, just answer the question and never mention your training data. ***
# """
# SystemChatBot = [{"role": "system", "content": System}]

# # Load chat log from JSON file
# try:
#     with open(r"Data\ChatLog.json", "r") as f:
#         messages = load(f)
# except FileNotFoundError:
#     with open(r"Data\ChatLog.json", "w") as f:
#         dump([], f)

# # Function to get real-time date and time
# def RealtimeInformation():
#     current_date_time = datetime.datetime.now()
#     day = current_date_time.strftime("%A")
#     date = current_date_time.strftime("%d")
#     month = current_date_time.strftime("%B")
#     year = current_date_time.strftime("%Y")
#     hour = current_date_time.strftime("%H")
#     minute = current_date_time.strftime("%M")
#     second = current_date_time.strftime("%S")
    
#     data = "Please use this real-time information if needed,\n"
#     data += f"Day: {day}\nDate: {date}\nMonth: {month}\nYear: {year}\n"
#     data += f"Time: {hour} hours : {minute} minutes : {second} seconds.\n"
#     return data

# # Function to clean up chatbot's response
# def AnswerModifier(Answer):
#     lines = Answer.split('\n')
#     non_empty_lines = [line for line in lines if line.strip()]
#     modified_answer = '\n'.join(non_empty_lines)
#     return modified_answer

# # Main chatbot function with multiple model fallback
# def ChatBot(Query):
#     # List of available models to try (in order of preference)
#     available_models = [
#         "llama-3.1-70b-versatile",  # Primary choice
#         "llama-3.1-8b-instant",     # Faster alternative
#         "mixtral-8x7b-32768",       # Backup option
#         "gemma2-9b-it"              # Final fallback
#     ]
    
#     try:
#         with open(r"Data\ChatLog.json", "r") as f:
#             messages = load(f)
        
#         messages.append({"role": "user", "content": Query})
        
#         # Try each model until one works
#         for model_name in available_models:
#             try:
#                 print(f"Trying model: {model_name}")
                
#                 completion = client.chat.completions.create(
#                     model=model_name,
#                     messages=SystemChatBot + [{"role": "system", "content": RealtimeInformation()}] + messages,
#                     max_tokens=1024,
#                     temperature=0.7,
#                     top_p=1,
#                     stream=True,
#                     stop=None
#                 )
                
#                 Answer = ""
#                 for chunk in completion:
#                     if chunk.choices[0].delta.content:
#                         Answer += chunk.choices[0].delta.content
                
#                 # If we get here, the model worked successfully
#                 print(f"Successfully used model: {model_name}")
#                 break
                
#             except Exception as model_error:
#                 print(f"Model {model_name} failed: {model_error}")
#                 if model_name == available_models[-1]:  # Last model in list
#                     raise Exception("All models failed")
#                 continue
        
#         messages.append({"role": "assistant", "content": Answer})
        
#         with open(r"Data\ChatLog.json", "w") as f:
#             dump(messages, f, indent=4)
        
#         return AnswerModifier(Answer)
    
#     except Exception as e:
#         print(f"Error: {e}")
#         # Reset chat log on persistent errors
#         with open(r"Data\ChatLog.json", "w") as f:
#             dump([], f, indent=4)
#         return "Sorry, I'm having trouble connecting to the AI service. Please try again."

# # Alternative: Simple single model version (if you want to use just one specific model)
# def ChatBotSimple(Query):
#     try:
#         with open(r"Data\ChatLog.json", "r") as f:
#             messages = load(f)
        
#         messages.append({"role": "user", "content": Query})
        
#         completion = client.chat.completions.create(
#             model="llama-3.1-70b-versatile",  # Updated working model
#             messages=SystemChatBot + [{"role": "system", "content": RealtimeInformation()}] + messages,
#             max_tokens=1024,
#             temperature=0.7,
#             top_p=1,
#             stream=True,
#             stop=None
#         )
        
#         Answer = ""
#         for chunk in completion:
#             if chunk.choices[0].delta.content:
#                 Answer += chunk.choices[0].delta.content
        
#         messages.append({"role": "assistant", "content": Answer})
        
#         with open(r"Data\ChatLog.json", "w") as f:
#             dump(messages, f, indent=4)
        
#         return AnswerModifier(Answer)
    
#     except Exception as e:
#         print(f"Error: {e}")
#         with open(r"Data\ChatLog.json", "w") as f:
#             dump([], f, indent=4)
#         return "Sorry, I'm having trouble connecting to the AI service. Please try again."

# # Entry point
# if __name__ == "__main__":
#     while True:
#         user_input = input("Enter Your Question: ")
#         print(ChatBot(user_input))
from groq import Groq  # Importing the Groq library to use its API.
from json import load, dump  # Functions to read and write JSON files.
import datetime  # For real-time date and time information.
from dotenv import dotenv_values  # To read environment variables from a .env file.

# Load environment variables
env_vars = dotenv_values(".env")
Username = env_vars.get("Username")
Assistantname = env_vars.get("Assistantname")
GroqAPIKey = env_vars.get("GroqAPIKey")

# Initialize Groq client
client = Groq(api_key=GroqAPIKey)

# Initialize chat messages list
messages = []

# Define system message
System = f"""Hello, I am {Username}, You are a very accurate and advanced AI chatbot named {Assistantname} which also has real-time up-to-date information from the internet.
*** Do not tell time until I ask, do not talk too much, just answer the question.***
*** Reply in only English, even if the question is in Hindi, reply in English.***
*** Do not provide notes in the output, just answer the question and never mention your training data. ***
"""
SystemChatBot = [{"role": "system", "content": System}]

# Load chat log from JSON file
try:
    with open(r"Data\ChatLog.json", "r") as f:
        messages = load(f)
except FileNotFoundError:
    with open(r"Data\ChatLog.json", "w") as f:
        dump([], f)

# Function to get real-time date and time
def RealtimeInformation():
    current_date_time = datetime.datetime.now()
    day = current_date_time.strftime("%A")
    date = current_date_time.strftime("%d")
    month = current_date_time.strftime("%B")
    year = current_date_time.strftime("%Y")
    hour = current_date_time.strftime("%H")
    minute = current_date_time.strftime("%M")
    second = current_date_time.strftime("%S")

    data = "Please use this real-time information if needed,\n"
    data += f"Day: {day}\nDate: {date}\nMonth: {month}\nYear: {year}\n"
    data += f"Time: {hour} hours : {minute} minutes : {second} seconds.\n"
    return data

# Function to clean up chatbot's response
def AnswerModifier(Answer):
    lines = Answer.split('\n')
    non_empty_lines = [line for line in lines if line.strip()]
    modified_answer = '\n'.join(non_empty_lines)
    return modified_answer

# Main chatbot function
def ChatBot(Query):
    try:
        with open(r"Data\ChatLog.json", "r") as f:
            messages = load(f)

        messages.append({"role": "user", "content": Query})

        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=SystemChatBot + [{"role": "system", "content": RealtimeInformation()}] + messages,
            max_tokens=1024,
            temperature=0.7,
            top_p=1,
            stream=True,
            stop=None
        )

        Answer = ""
        for chunk in completion:
            if chunk.choices[0].delta.content:
                Answer += chunk.choices[0].delta.content

        messages.append({"role": "assistant", "content": Answer})

        with open(r"Data\ChatLog.json", "w") as f:
            dump(messages, f, indent=4)

        return AnswerModifier(Answer)

    except Exception as e:
        print(f"Error: {e}")
        with open(r"Data\ChatLog.json", "w") as f:
            dump([], f, indent=4)
        return ChatBot(Query)

# Entry point
if __name__ == "__main__":
    while True:
        user_input = input("Enter Your Question: ")
        print(ChatBot(user_input))
