import traceback
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, ToolMessage
from langchain_openai import ChatOpenAI
from src.config import (
    API_KEY,
    BASE_URL,
    MODEL_NAME,
    MODEL_TEMPERATURE,
    MODEL_MAX_TOKENS,
    SYSTEM_PROMPT,
)
from src.tools import get_address_tools


class ChatBot:

    def __init__(self, api_key=None):
        self.api_key = api_key or API_KEY
        self.tools = get_address_tools()
        self.tool_map = {tool.name: tool for tool in self.tools}
        self.system_prompt = SYSTEM_PROMPT
        self.chat_history = []

        self.llm = self._initialize_llm()

    def _initialize_llm(self):
        model = ChatOpenAI(
            model_name=MODEL_NAME,
            temperature=MODEL_TEMPERATURE,
            max_tokens=MODEL_MAX_TOKENS,
            base_url=BASE_URL,
            api_key=self.api_key,
        )
        return model.bind_tools(self.tools)

    def chat(self, user_input: str) -> str:
        try:
            messages = [SystemMessage(content=self.system_prompt)]
            messages.extend(self.chat_history)
            messages.append(HumanMessage(content=user_input))

            response = self.llm.invoke(messages)

            if hasattr(response, "tool_calls") and response.tool_calls:
                messages.append(response)

                for tool_call in response.tool_calls:
                    tool_name = tool_call["name"]
                    tool_args = tool_call["args"]
                    tool_call_id = tool_call["id"]

                    if tool_name in self.tool_map:
                        try:
                            tool_result = self.tool_map[tool_name].invoke(tool_args)
                            tool_message = ToolMessage(
                                content=str(tool_result), tool_call_id=tool_call_id
                            )
                        except Exception as e:
                            tool_message = ToolMessage(
                                content=f"❌ Lỗi khi thực thi tool: {str(e)}",
                                tool_call_id=tool_call_id,
                            )
                    else:
                        tool_message = ToolMessage(
                            content=f"❌ Không tìm thấy tool: {tool_name}",
                            tool_call_id=tool_call_id,
                        )

                    messages.append(tool_message)

                final_response = self.llm.invoke(messages)
                response_text = final_response.content
            else:
                response_text = response.content

            self.chat_history.append(HumanMessage(content=user_input))
            self.chat_history.append(AIMessage(content=response_text))

            return response_text

        except Exception as e:
            error_msg = f"⚠️ Đã xảy ra lỗi: {str(e)}"
            print(f"DEBUG Error: {e}")
            traceback.print_exc()
            return error_msg

    def reset(self):
        self.chat_history = []
        print("🔄 Đã reset lịch sử hội thoại")

    def get_history(self):
        return self.chat_history
