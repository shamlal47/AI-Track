import dotenv
from os import getenv
from openai import OpenAI
import tiktoken

dotenv.load_dotenv()

class ChatBot:
    def __init__(self):

        self.llm =OpenAI(
        api_key=getenv('OPENROUTER_API_KEY'),
        base_url="https://openrouter.ai/api/v1"
        )

        self.messages = [{
        'role': 'system',
        'content':'you are a friendly chat bot named sonic.introduce with name in first message.give short and helpful answer'
    }]
        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0

    def bot(self,message):
    
        self.messages.append({
        'role': 'user',
        'content':message
        })
        response = self.llm.chat.completions.create(
            model='openai/gpt-oss-20b',
            # pyrefly: ignore[bad-argument-type]
            messages= self.messages)
    
        response_text =  response.choices[0].message.content

        self.messages.append({
        'role': 'assistand',
        # pyrefly: ignore[bad-assignment]
        'content':response_text
        })
        if response.usage is not None:
            self.total_tokens += response.usage.total_tokens
            self.input_tokens += response.usage.prompt_tokens
            self.output_tokens += response.usage.completion_tokens
    
        return response_text

    def chat(self):
     while True:
        user_input = input("Ask something \n")

        if user_input == 't':
            break

        bot_answer = self.bot(user_input)
        print(bot_answer)

    def report(self):
        for message in self.messages:
            print(message)
        print(f'Consumed tokens : {self.total_tokens}')    

def main():
   bot = ChatBot()
   bot.chat()
   bot.report()
   



if __name__ == '__main__':
    main()
