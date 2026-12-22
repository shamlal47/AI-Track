import dotenv
from os import getenv
from openai import OpenAI

dotenv.load_dotenv()


llm =OpenAI(
    api_key=getenv('OPENROUTER_API_KEY'),
    base_url="https://openrouter.ai/api/v1"
)

messages = [{
        'role': 'system',
        'content':'you are a friendly chat bot named sonic.introduce with name in first message.give short and helpful answer'
    }]

def bot(message):
    messages.append({
        'role': 'user',
        'content':message
    })
    response = llm.chat.completions.create(
        model='openai/gpt-oss-20b',
        # pyrefly: ignore[bad-argument-type]
        messages= messages)
    
    response_text =  response.choices[0].message.content

    messages.append({
        'role': 'assistand',
        # pyrefly: ignore[bad-assignment]
        'content':response_text
    })

    return response_text

def chat():
     while True:
        user_input = input("Ask something \n")

        if user_input == 't':
            break

        bot_answer = bot(user_input)
        print(bot_answer)


def main():
   chat()



if __name__ == '__main__':
    main()
