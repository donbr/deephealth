"""Deep Health Wellness Agent - Main Entry Point.

An interactive CLI for the multi-subagent wellness coaching system.

Note: Planning/todo functionality is now provided by the built-in TodoListMiddleware
from deepagents, which provides write_todos and read_todos tools automatically.
See AGENTS.md for wellness-specific planning guidance.
"""

import os
import sys
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Verify required API keys
required_keys = ["ANTHROPIC_API_KEY", "OPENAI_API_KEY"]
missing_keys = [key for key in required_keys if not os.getenv(key)]
if missing_keys:
    print(f"Error: Missing required API keys: {', '.join(missing_keys)}")
    print("Please set these in your .env file or environment.")
    sys.exit(1)


def print_banner():
    """Print the welcome banner."""
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║              DEEP HEALTH WELLNESS AGENT                           ║
║                                                                   ║
║         Your AI-Powered Wellness Coach                            ║
║                                                                   ║
║    Specialists:                                                   ║
║    • Exercise Coach - Fitness and movement guidance               ║
║    • Nutrition Coach - Meal planning and diet optimization        ║
║    • Mindfulness Coach - Stress, sleep, and mental wellness       ║
║                                                                   ║
║    Commands:                                                      ║
║    • Type your message to chat                                    ║
║    • 'quit' or 'exit' to leave                                    ║
║    • 'profile' to see your profile                                ║
║    • 'safety' to see your safety context                          ║
║    • 'clear' to reset the session                                 ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
""")


def run_interactive():
    """Run the interactive CLI session."""
    from src.agents.coordinator import create_wellness_coordinator
    from src.tools.memory import get_user_profile, get_safety_context
    from src.memory.store import reset_memory_store

    print_banner()

    # Generate a session user ID
    user_id = f"user_{datetime.now().strftime('%Y%m%d%H%M%S')}"
    print(f"Session started. Your user ID: {user_id}")
    print("Type 'quit' to exit.\n")

    # Create the wellness coordinator
    print("Initializing wellness coordinator...")
    try:
        coordinator = create_wellness_coordinator()
        print("Coordinator ready!\n")
    except Exception as e:
        print(f"Error initializing coordinator: {e}")
        print("Make sure all dependencies are installed: uv pip install -e .")
        sys.exit(1)

    # Conversation history
    messages = []

    while True:
        try:
            # Get user input
            user_input = input("\nYou: ").strip()

            if not user_input:
                continue

            # Handle commands
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\nThank you for using Deep Health Wellness Agent. Take care!")
                break

            if user_input.lower() == 'profile':
                print("\n" + get_user_profile.invoke({"user_id": user_id}))
                continue

            if user_input.lower() == 'safety':
                print("\n" + get_safety_context.invoke({"user_id": user_id}))
                continue

            if user_input.lower() == 'clear':
                reset_memory_store()
                messages = []
                print("\nSession cleared. Starting fresh!")
                continue

            # Add user message with user_id context
            if not messages:
                # First message - include user_id
                user_input = f"My user_id is {user_id}.\n\n{user_input}"

            messages.append({"role": "user", "content": user_input})

            # Get response from coordinator
            print("\nCoordinator: ", end="", flush=True)

            try:
                result = coordinator.invoke({"messages": messages})
                response = result["messages"][-1].content

                # Handle response (might be a list of content blocks)
                if isinstance(response, list):
                    response_text = ""
                    for block in response:
                        if hasattr(block, 'text'):
                            response_text += block.text
                        elif isinstance(block, dict) and 'text' in block:
                            response_text += block['text']
                        elif isinstance(block, str):
                            response_text += block
                    response = response_text

                print(response)

                # Add to conversation history
                messages.append({"role": "assistant", "content": response})

            except Exception as e:
                print(f"\nError getting response: {e}")
                # Remove the failed message
                messages.pop()

        except KeyboardInterrupt:
            print("\n\nInterrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\nUnexpected error: {e}")


def run_test():
    """Run a quick test of the system."""
    from src.agents.coordinator import create_wellness_coordinator
    from src.tools.memory import get_user_profile, get_safety_context, save_safety_info
    from src.memory.store import reset_memory_store

    print("=" * 70)
    print("           DEEP HEALTH WELLNESS AGENT - SYSTEM TEST")
    print("=" * 70)

    # Reset state
    reset_memory_store()

    user_id = "test_user_wellness"

    # Pre-populate safety context
    save_safety_info.invoke({
        "user_id": user_id,
        "safety_type": "allergies",
        "info": "Peanuts, shellfish"
    })
    save_safety_info.invoke({
        "user_id": user_id,
        "safety_type": "medical_conditions",
        "info": "Mild lower back pain"
    })

    print("\n1. Creating wellness coordinator...")
    try:
        coordinator = create_wellness_coordinator()
        print("   Coordinator created successfully!")
    except Exception as e:
        print(f"   Error: {e}")
        return

    print("\n2. Testing initial assessment...")
    try:
        result = coordinator.invoke({
            "messages": [{
                "role": "user",
                "content": f"""Hi! My user_id is {user_id}.

I'm looking to improve my overall wellness. I've been feeling tired and stressed
lately, not sleeping well, and my diet has been poor. I used to exercise but
stopped a few months ago.

Can you help me create a plan to get back on track?"""
            }]
        })

        response = result["messages"][-1].content
        if isinstance(response, list):
            response = str(response)
        print("\n   COORDINATOR RESPONSE:")
        print("   " + "-" * 60)
        print("   " + response[:1500].replace("\n", "\n   ") + "...")

    except Exception as e:
        print(f"   Error: {e}")
        import traceback
        traceback.print_exc()

    print("\n3. Checking user profile...")
    print(get_user_profile.invoke({"user_id": user_id}))

    print("\n4. Checking safety context...")
    print(get_safety_context.invoke({"user_id": user_id}))

    print("\n" + "=" * 70)
    print("                      TEST COMPLETE")
    print("=" * 70)


def main():
    """Main entry point."""
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_test()
    else:
        run_interactive()


if __name__ == "__main__":
    main()
