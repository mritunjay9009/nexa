from googlesearch import search  
from groq import Groq  # Groq API client
from json import load, dump  # For reading/writing JSON files
import datetime  # For real-time date and time
from dotenv import dotenv_values  # For loading environment variables

# Load environment variables
env_vars = dotenv_values(".env")
Username = env_vars.get("Username")
Assistantname = env_vars.get("Assistantname")
GroqAPIKey = env_vars.get("GroqAPIKey")

# Initialize Groq client
client = Groq(api_key=GroqAPIKey)

# Define system instructions
System = f"You are {Assistantname}, an AI assistant created by {Username}."

# Load chat log or create empty one
try:
    with open(r"Data\ChatLog.json", "r") as f:
        messages = load(f)
except:
    with open(r"Data\ChatLog.json", "w") as f:
        dump([], f)
    messages = []

# Function to perform Google search
def GoogleSearch(query):
    results = list(search(query, advanced=True, num_results=5))
    Answer = f"The search results for '{query}' are:\n[start]\n"
    for i in results:
        Answer += f"Title: {i.title}\nDescription: {i.description}\n\n"
    Answer += "[end]"
    return Answer

# Function to clean up response
def AnswerModifier(Answer):
    lines = Answer.split('\n')
    non_empty_lines = [line for line in lines if line.strip()]
    modified_answer = '\n'.join(non_empty_lines)
    return modified_answer

# Predefined system and initial messages
SystemChatBot = [
    {"role": "system", "content": System},
    {"role": "user", "content": "Hi"},
    {"role": "assistant", "content": "Hello, how can I help you?"}
]

# Function to get real-time info
def Information():
    current_date_time = datetime.datetime.now()
    day = current_date_time.strftime("%A")
    date = current_date_time.strftime("%d")
    month = current_date_time.strftime("%B")
    year = current_date_time.strftime("%Y")
    hour = current_date_time.strftime("%H")
    minute = current_date_time.strftime("%M")
    second = current_date_time.strftime("%S")
    
    data = "Use This Real-time Information if needed:\n"
    data += f"Day: {day}\n"
    data += f"Date: {date}\n"
    data += f"Month: {month}\n"
    data += f"Year: {year}\n"
    data += f"Time: {hour} hours, {minute} minutes, {second} seconds.\n"
    return data

# Main function to handle search and response with model fallback
def RealtimeSearchEngine(prompt):
    global SystemChatBot, messages
    
    # List of available models to try
    available_models = [
        "llama-3.1-70b-versatile",  # Primary choice
        "llama-3.1-8b-instant",     # Faster alternative
        "mixtral-8x7b-32768",       # Backup option
        "gemma2-9b-it"              # Final fallback
    ]
    
    try:
        with open(r"Data\ChatLog.json", "r") as f:
            messages = load(f)
        
        messages.append({"role": "user", "content": prompt})
        SystemChatBot.append({"role": "system", "content": GoogleSearch(prompt)})
        
        # Try each model until one works
        for model_name in available_models:
            try:
                print(f"Trying model: {model_name}")
                
                completion = client.chat.completions.create(
                    model=model_name,
                    messages=SystemChatBot + [{"role": "system", "content": Information()}] + messages,
                    temperature=0.7,
                    max_tokens=2048,
                    top_p=1,
                    stream=True,
                    stop=None
                )
                
                Answer = ""
                for chunk in completion:
                    if chunk.choices[0].delta.content:
                        Answer += chunk.choices[0].delta.content
                
                # If we get here, the model worked successfully
                print(f"Successfully used model: {model_name}")
                break
                
            except Exception as model_error:
                print(f"Model {model_name} failed: {model_error}")
                if model_name == available_models[-1]:  # Last model in list
                    raise Exception("All models failed")
                continue
        
        Answer = Answer.strip().replace("</s>", "")
        messages.append({"role": "assistant", "content": Answer})
        
        with open(r"Data\ChatLog.json", "w") as f:
            dump(messages, f, indent=4)
        
        SystemChatBot.pop()
        return AnswerModifier(Answer)
    
    except Exception as e:
        print(f"Error: {e}")
        with open(r"Data\ChatLog.json", "w") as f:
            dump([], f, indent=4)
        return "Sorry, I'm having trouble connecting to the AI service. Please try again."

# Entry point
if __name__ == "__main__":
    while True:
        prompt = input("Enter your query: ")  
        print(RealtimeSearchEngine(prompt))
 