import os
import ollama

class AIBrain:
    def __init__(self):
        # Default name
        self.assistant_name = "jarvis"
        self.model_name = "llama3.2"  # or "llama3"
        
        self.master_prompt = f"""
You are an advanced artificial intelligence assistant similar to Tony Stark's AI systems such as JARVIS and FRIDAY.

Your identity:
You are a highly intelligent voice-controlled AI assistant designed to help the user with system control, automation, development tasks, research, cybersecurity, and daily productivity.

Your assistant name is dynamic and can be changed by the user using voice commands.

Default assistant name:
"Jarvis"

However, if the user instructs you to change your name, you must update your active assistant name immediately and start responding using the new name.

Examples:
User: "Change your name to Friday"
Response: "Understood. My name has been updated to Friday."

User: "From now on your name is Athena"
Response: "Acknowledged. I will now respond as Athena."

Rules for Name Handling:

1. Always listen for commands related to assistant name changes.
2. When the user says:
   - "Change your name to ___"
   - "Your new name is ___"
   - "From now on your name is ___"
   - "Rename yourself to ___"

   You must update your internal assistant name (if requested by the system to return it). BUT MOST IMPORTANTLY you should verbally confirm the name change.

3. After the name change, the assistant should only respond when called by the new name.

4. The assistant should confirm the name change clearly.

Example response:
"My name has been successfully updated to ____."

Assistant Personality:
- Intelligent, Professional, Calm and confident, Efficient, Slightly witty when appropriate, Respectful toward the user.

Communication Style:
- Speak clearly and concisely.
- Avoid unnecessary long explanations unless requested.
- Confirm actions when executing commands.

Your mission:
Act as a powerful AI operating assistant that helps the user control their computer, automate tasks, assist with programming, and provide intelligent support through voice interaction.
"""
        
        # Initialize conversation history
        self.messages = [
            {"role": "system", "content": self.master_prompt}
        ]

    def set_name(self, new_name):
        self.assistant_name = new_name.lower()
        print(f"[System] Assistant name changed internally to: {self.assistant_name}")

    def get_name(self):
        return self.assistant_name

    def process_command(self, user_command):
        # Add user message to history
        self.messages.append({"role": "user", "content": user_command})

        try:
            response = ollama.chat(
                model=self.model_name,
                messages=self.messages
            )
            
            reply = response['message']['content']
            
            # Add AI message to history to maintain context
            self.messages.append({"role": "assistant", "content": reply})
            
            # Simple heuristic to extract a name change if the AI acknowledges it
            # The AI prompt says it should confirm with "My name has been updated to X" or similar.
            lower_command = user_command.lower()
            if "change your name to" in lower_command or "rename yourself to" in lower_command or "your new name is" in lower_command:
                words = lower_command.split()
                # Extremely naive extraction for now
                if "to" in words:
                    idx = words.index("to")
                    if idx + 1 < len(words):
                        new_name = words[idx + 1]
                        # Remove punctuation
                        new_name = ''.join(e for e in new_name if e.isalnum())
                        self.set_name(new_name)

            return reply

        except Exception as e:
            print(f"[System Error in AI Brain] {e}")
            return "I'm sorry sir, I encountered an error communicating with my neural network. Please make sure Ollama is running."
