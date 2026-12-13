import ollama
import textwrap

WIDTH = 80

while True:
    user = input("You: ") #User Input

    if user.lower() == "exit":
        break

    print("AI: ", end="", flush=True)

    stream = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": user}],
        stream=True
    )

    line = ""

    for chunk in stream:
        text = chunk.message.content

        for char in text:
            line += char

            wrapped = textwrap.wrap(
                line,
                width=WIDTH,
                break_long_words=False,
                break_on_hyphens=False
            )

            if len(wrapped) > 1:
                print(wrapped[0])
                print("    ", end="")
                line = wrapped[1]

    print(line)
