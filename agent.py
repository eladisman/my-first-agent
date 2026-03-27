import os
import shutil
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# 1. SETUP - Connecting to the NVIDIA "Brain"
client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.environ.get("NVIDIA_API_KEY")
)

# 2. THE TOOLS (The "Hands")
# Using a Windows-friendly path variable
DOWNLOADS_PATH = "C:/Users/uzer/Downloads"

def list_downloads():
    # os.path.exists checks if the folder is actually there
    if not os.path.exists(DOWNLOADS_PATH):
        return f"Error: Directory {DOWNLOADS_PATH} not found."
    
    return [f for f in os.listdir(DOWNLOADS_PATH) if os.path.isfile(os.path.join(DOWNLOADS_PATH, f))]

def move_file(filename, category):
    target_dir = os.path.join(DOWNLOADS_PATH, category)
    
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
        
    source = os.path.join(DOWNLOADS_PATH, filename)
    destination = os.path.join(target_dir, filename)
    
    shutil.move(source, destination)
    return f"Successfully moved {filename} to {category}"

# 3. TOOL DEFINITIONS
tools = [
    {
        "type": "function",
        "function": {
            "name": "list_downloads",
            "description": "Get a list of all files currently in the Windows Downloads folder.",
        }
    }
]

def run_agent_loop(user_goal):
    # System prompt updated for Windows and local execution
    messages = [
        {
            "role": "system", 
            "content": f"""You are a Windows-native file organizer. 
            STRICT RULES:
            1. ENVIRONMENT: You are on Windows. Use CMD/PowerShell logic.
            2. COMMANDS: Never suggest 'ls'. Use the provided python functions only.
            3. PATHS: Use '{DOWNLOADS_PATH}' with forward slashes for Python compatibility."""
        },
        {"role": "user", "content": user_goal}
    ]

    # FIRST CALL
    response = client.chat.completions.create(
        model="meta/llama-3.1-70b-instruct",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    response_message = response.choices[0].message
    
    if response_message.tool_calls:
        for tool_call in response_message.tool_calls:
            function_name = tool_call.function.name

            if function_name == "list_downloads":
                files = list_downloads()
                
                messages.append(response_message) 
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": function_name,
                    "content": str(files)
                })

                # SECOND CALL
                final_response = client.chat.completions.create(
                    model="meta/llama-3.1-70b-instruct",
                    messages=messages
                )
                return final_response.choices[0].message.content
    
    return response_message.content