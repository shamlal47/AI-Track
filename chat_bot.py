
def bot(message):
    answer = "bot:Hello.how can i help you"
    return answer


def main():
    user_input = input("Ask something")
    bot_answer = bot(user_input)
    print(bot_answer)


if __name__ == '__main__':
    main()
