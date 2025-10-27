import os
from dotenv import load_dotenv

load_dotenv()


def main():
    print("Starting the Langraph project...")

    # Example of accessing environment variables
    openai_api_key = os.getenv("OPENAI_API_KEY")
    langfuse_public_key = os.getenv("LANGFUSE_PUBLIC_KEY")

    if not openai_api_key:
        raise ValueError("OPENAI_API_KEY is not set in the environment variables.")

    if not langfuse_public_key:
        raise ValueError("LANGFUSE_PUBLIC_KEY is not set in the environment variables.")

    print("Successfully loaded environment variables.")
    # Here you can initialize Langfuse and start building your Langgraph application
    print("Project setup is complete. You can now build your Langgraph application.")


if __name__ == "__main__":
    main()
