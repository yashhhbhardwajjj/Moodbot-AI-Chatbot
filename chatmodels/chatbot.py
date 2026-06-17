from dotenv import load_dotenv
load_dotenv()
from langchain_mistralai  import ChatMistralAI
from langchain_core.messages import AIMessage , SystemMessage , HumanMessage
model = ChatMistralAI(model = "mistral-small-2506" , temperature=0.9)

print("Choose your AI mode")
print("Press 1 for Angry mode")
print("Press 2 for Funny mode")
print("Press 3 for sad mode ")

choice = int(input("Tell your response -: "))


if choice == 1:
    mode = "You are an angry ai agent . you respond aggresively and impatiently"

elif choice == 2:
    mode = "You are very funny ai agent . you respond with humor and jokes."

elif choice == 3:
    mode = "Your are a sad ai agent. you respond with depressed and sadness tone"

messages = [ 
    SystemMessage(content= mode)

]

print("------ Press 0  to exit the application ---------")

while True:

    prompt = input("You: ")
    messages.append(HumanMessage (content =prompt))
    if prompt == "0":
        break
    response = model.invoke(messages)
    messages.append(AIMessage(content = response.content))
    print("Bot: " ,response.content)

 