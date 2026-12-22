import dotenv
from os import getenv
from openai import OpenAI

dotenv.load_dotenv()


llm =OpenAI(
    api_key=getenv('OPENROUTER_API_KEY'),
    base_url="https://openrouter.ai/api/v1"
)


def bot(message):
    response = llm.chat.completions.create(
        model='openai/gpt-oss-20b',
        messages=[{
        'role': 'user',
        'content':message
    }])
    
    return response.choices[0].message.content


def main():
    while True:
        user_input = input("Ask something \n")

        if user_input == 't':
            break

        bot_answer = bot(user_input)
        print(bot_answer)


if __name__ == '__main__':
    main()
