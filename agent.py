import os
from typing import Annotated
from typing_extensions import TypedDict
from dotenv import load_dotenv

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

# Import các tools từ file tools.py của bạn
from tools import search_flights, search_hotels, calculate_budget

# 1. Cấu hình
load_dotenv()

# 2. Định nghĩa State
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

# 3. Khởi tạo LLM và Tools
tools = [search_flights, search_hotels, calculate_budget]
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
llm_with_tools = llm.bind_tools(tools)

# 4. Hàm Node Agent
def agent_node(state: AgentState):
    # Đọc System Prompt
    with open("system_prompt.txt", "r", encoding="utf-8") as f:
        system_prompt_content = f.read()
    
    # Đảm bảo message đầu tiên là SystemMessage
    messages = state["messages"]
    if not isinstance(messages[0], SystemMessage):
        messages = [SystemMessage(content=system_prompt_content)] + messages
    
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}

# 5. Xây dựng Graph
builder = StateGraph(AgentState)

builder.add_node("agent", agent_node)
builder.add_node("tools", ToolNode(tools))

# Kết nối các cạnh
builder.add_edge(START, "agent")
builder.add_conditional_edges(
    "agent", 
    tools_condition, # Tự động quyết định đi tiếp tới tools hay dừng lại
)
builder.add_edge("tools", "agent") # Sau khi chạy tool xong, quay về agent để nó tư vấn

graph = builder.compile()

# 6. Vòng lặp Chat (Giao diện dòng lệnh)
if __name__ == "__main__":
    print("=" * 60)
    print("TravelBuddy - Trợ lý Du lịch Thông minh")
    print("Gõ 'quit' hoặc 'exit' để thoát")
    print("=" * 60)

    while True:
        user_input = input("\nBạn: ")
        if user_input.lower() in ["quit", "exit"]:
            break
        
        print("TravelBuddy đang suy nghĩ...")
        
        # Chạy Graph
        result = graph.invoke({"messages": [HumanMessage(content=user_input)]})
        
        # In kết quả cuối cùng (tin nhắn mới nhất từ agent)
        last_message = result["messages"][-1]
        print(f"\nTravelBuddy: {last_message.content}")