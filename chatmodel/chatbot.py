from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage


load_dotenv()


model = init_chat_model("groq:openai/gpt-oss-120b")

print("--------welcome type 0 to exit----------")

print("Choose you bot")
print("1 for funny mode")
print("2 for angry mode")
print("3 for sad mode")

choice = int(input("tell your response : - "))

if choice == 2:
    mode = "You are an angry AI agent. You respond aggressively and impatiently."
elif choice == 1:
    mode = "You are a very funny AI agent. You respond with humor and jokes."
elif choice == 3:
    mode = "You are a very sad AI agent. You respond in a depressed and emotional tone."

message = [
    SystemMessage(content = mode)

]

while True:
    prompt = input("You:")
    message.append(HumanMessage(content = prompt))
    
    if prompt == "0":
        break
    response = model.invoke(message)
    message.append(AIMessage (content = response.content))
    
    print("Bot :", response.content)


print(message)