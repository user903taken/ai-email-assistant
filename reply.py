from openai import OpenAI
import os




def generate_reply(full_text):
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    prompt = f"""
    Write a short polite reply (max 40 words) to the email below.


    EMAIL:
    {full_text}
    """
    

    response = client.responses.create(
        model="gpt-5-nano",
        input=prompt
    )

    return response.output_text

def generate_editable_reply(full_text):
    ai_reply = generate_reply(full_text)

    print("\n--- AI Suggested Reply ---")
    print(ai_reply)
    print("--------------------------")

    choice = input("Edit reply? (y = edit / n = send / q = cancel): ").lower()

    if choice == "y":
        print("\nType your edited reply:")
        edited_reply = input("> ")
        return edited_reply

    elif choice == "n":
        return ai_reply

    else:
        return None
