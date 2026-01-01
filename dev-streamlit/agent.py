#    api_key = "AIzaSyCQLH8OD-XVKiv-hE_fiwVNEf_TgW3OmHM"
import streamlit as st
import os
from google import genai
from google.genai import types

# --- Configuration ---
st.set_page_config(page_title="Smart Home Controller", page_icon="🏠")

# --- UI Layout ---
st.title("🏠 Smart Home Controller")
st.markdown("Control your lights using **Text** or **Voice** (powered by Gemini 2.0 Flash).")

# Sidebar for API Key
api_key = st.sidebar.text_input("Google API Key", type="password")
if not api_key:
    # Try getting from environment variable
    api_key = "[GEMINI API KEY]"

if not api_key:
    st.warning("Please enter your Google API Key in the sidebar to continue.")
    st.stop()

# Initialize Client
client = genai.Client(api_key=api_key)
MODEL_ID = "gemini-2.0-flash-exp"

# --- System Instructions ---
SYSTEM_PROMPT = """
Role: You are an intelligent Home Automation Agent.
Objective: Interpret user commands from voice or text and control smart home devices via the provided tools.
Rules:
1. Directness: If the user wants to switch a light, call the control_light tool immediately. Do not ask for confirmation unless the location is ambiguous.
2. Ambiguity: If the user says "Turn on the light" but doesn't say which room, ask "Which room would you like me to light up?"
3. Personality: Be concise. After turning on a light, simply say "Done" or "Bedroom light is on."
4. Safety: If the user asks for something dangerous (e.g., "turn on the stove for 5 hours"), refuse politely.
"""

# --- Tool Definition ---
# This function defines the tool structure for the model
import requests

AWS_ENDPOINT = "http://app.eba-zm4ayxbu.us-east-1.elasticbeanstalk.com/publish"

def control_light(location: str, action: str):
    """
    Calls AWS Lambda via REST API to control lights
    """
    print("Called control_light")
    payload = {
        "deviceId": location,
        "state": action.upper(),
        "message": f"Turn {action} {location} light"
    }

    try:
        response = requests.post(
            AWS_ENDPOINT,
            json=payload,
            timeout=5
        )

        response.raise_for_status()
        return {
            "status": "success",
            "aws_response": response.json()
        }

    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "error": str(e)
        }

def control_light_mock(location: str, action: str):
    """
    Controls the smart home lights in a specific location.
    
    Args:
        location: The specific room or area (e.g., 'bedroom', 'kitchen', 'living room').
        action: The action to perform. Must be either 'on' or 'off'.
    """
    print("Called control_light")
    # In a real app, this would send a REST request to a Hue Bridge or Home Assistant
    return {"status": "success", "location": location, "action": action}

# --- Helper Functions ---
def process_input(user_input_content):
    """Sends text or audio content to Gemini with tool definitions."""
    
    with st.spinner("Processing command..."):
        try:
            # 1. Define the tool configuration with System Instructions
            tool_config = types.GenerateContentConfig(
                tools=[control_light],
                system_instruction=SYSTEM_PROMPT,
                # Force the model to use the tool if appropriate, or AUTO
                tool_config=types.ToolConfig(
                    function_calling_config=types.FunctionCallingConfig(
                        mode="AUTO" 
                    )
                )
            )

            # 2. Generate content
            response = client.models.generate_content(
                model=MODEL_ID,
                contents=[user_input_content],
                config=tool_config
            )

            # --- DEBUGGING: View Raw Response ---
            with st.expander("🛠️ Debug: Raw Model Response"):
                st.write(response)
            # ------------------------------------

            # 3. Handle the response
            # Check if the model wants to call a function
            if response.candidates and response.candidates[0].content.parts:
                for part in response.candidates[0].content.parts:
                    
                    # Check for function call
                    if part.function_call:
                        st.toast(f"🤖 Model decided to call: {part.function_call.name}")
                        handle_function_call(part.function_call)
                        return # Stop after executing the command for this demo

            # If no function call, just print the text response
            if response.text:
                st.chat_message("assistant").write(response.text)
            else:
                st.chat_message("assistant").write("I heard you, but I wasn't sure what device to control.")

        except Exception as e:
            st.error(f"An error occurred: {e}")

def handle_function_call(function_call):
    """Executes the tool and displays the mock API payload."""
    fn_name = function_call.name
    fn_args = function_call.args
    print("Called handle_function_call")
    # --- DEBUGGING ---
    st.sidebar.warning(f"DEBUG: Function '{fn_name}' triggered with args: {fn_args}")
    print(f"DEBUG: Function '{fn_name}' triggered with args: {fn_args}")
    # -----------------

    if fn_name == "control_light":
        st.subheader("🔌 AWS Lambda Triggered")

        result = control_light(
            location=fn_args.get("location"),
            action=fn_args.get("action")
        )

        st.json(result)

        if result.get("status") == "success":
            st.success(
                f"✅ {fn_args.get('location').capitalize()} light turned {fn_args.get('action')}"
            )
        else:
            st.error("❌ Failed to control light")

    # if fn_name == "control_light":
    #     # Visual feedback for the "API Call"
    #     st.subheader("🔌 REST API Triggered")
        
    #     # Mock payload visualization
    #     mock_payload = {
    #         "endpoint": "/api/v1/lights/control",
    #         "method": "POST",
    #         "timestamp": "2023-10-27T10:00:00Z",
    #         "body": {
    #             "location": fn_args.get("location"),
    #             "state": fn_args.get("action").upper()
    #         }
    #     }
        
    #     st.json(mock_payload)
        
    #     # Confirmation message
    #     action_emoji = "🟡" if fn_args.get("action") == "on" else "⚫"
    #     st.success(f"Action Confirmed: Turned {fn_args.get('action')} the {fn_args.get('location')} lights. {action_emoji}")

# --- Main App Logic ---

# 1. Audio Input (Voice)
st.subheader("🎙️ Voice Command")
audio_value = st.audio_input("Record a voice command")

if audio_value:
    # Read the audio bytes
    audio_bytes = audio_value.read()
    
    # Display what we are doing
    st.info(f"Sending {len(audio_bytes)} bytes of audio to Gemini...")
    
    # Create the Content object for audio with explicit role
    # Note: st.audio_input usually returns 'audio/wav'
    prompt = types.Content(
        role="user",
        parts=[
            types.Part.from_bytes(data=audio_bytes, mime_type="audio/wav"),
            types.Part.from_text(text="Listen to this audio and control the smart home devices if requested.")
        ]
    )
    
    process_input(prompt)

# 2. Text Input (Chat)
st.subheader("💬 Text Command")
text_input = st.chat_input("Type a command (e.g., 'Turn on the kitchen lights')")

if text_input:
    st.chat_message("user").write(text_input)
    
    # Create the Content object for text with explicit role
    prompt = types.Content(
        role="user",
        parts=[
            types.Part.from_text(text=text_input)
        ]
    )
    
    process_input(prompt)

# Debug helper
with st.expander("See System Instructions"):
    st.text(SYSTEM_PROMPT)