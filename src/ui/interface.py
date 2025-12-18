import gradio as gr
from src.chatbot import ChatBot
from src.config import (
    UI_TITLE,
    UI_DESCRIPTION,
    UI_GUIDE,
    UI_TIPS,
    UI_FOOTER,
    SERVER_HOST,
    SERVER_PORT,
)


class GradioInterface:

    def __init__(self, api_key=None):
        self.chatbot = ChatBot(api_key=api_key)
        self.demo = None

    def chat_handler(self, message, history):
        try:
            bot_response = self.chatbot.chat(message)
            return bot_response
        except Exception as e:
            return f"⚠️ Đã xảy ra lỗi: {str(e)}\n💡 Vui lòng thử lại hoặc kiểm tra định dạng địa chỉ."

    def reset_handler(self):
        self.chatbot.reset()
        return None

    def respond(self, message, chat_history):
        if not message.strip():
            return chat_history, ""

        bot_response = self.chat_handler(message, chat_history)
        chat_history.append({"role": "user", "content": message})
        chat_history.append({"role": "assistant", "content": bot_response})
        return chat_history, ""

    def retry_handler(self, history):
        if history and len(history) >= 2:
            # Remove last assistant message and return the user message
            last_user_msg = (
                history[-2]["content"] if history[-2]["role"] == "user" else ""
            )
            return history[:-2], last_user_msg
        return [], ""

    def build_interface(self):
        with gr.Blocks(title=UI_TITLE) as demo:

            gr.Markdown(UI_DESCRIPTION)

            with gr.Row():
                with gr.Column(scale=2):
                    chatbot_ui = gr.Chatbot(
                        label="💬 Trò chuyện",
                        height=500,
                        avatar_images=(None, "🤖"),
                    )

                    with gr.Row():
                        msg = gr.Textbox(
                            label="Nhập tin nhắn",
                            placeholder="Ví dụ: Chuyển đổi địa chỉ phường 1, Tân Bình, HCM",
                            scale=4,
                            lines=2,
                        )
                        submit_btn = gr.Button("📤 Gửi", variant="primary", scale=1)

                    with gr.Row():
                        clear_btn = gr.Button("🗑️ Xóa lịch sử")
                        retry_btn = gr.Button("🔄 Thử lại")

                with gr.Column(scale=1):
                    gr.Markdown(UI_GUIDE)
                    gr.Markdown(UI_TIPS)

            gr.Markdown(UI_FOOTER)

            msg.submit(self.respond, [msg, chatbot_ui], [chatbot_ui, msg])
            submit_btn.click(self.respond, [msg, chatbot_ui], [chatbot_ui, msg])

            clear_btn.click(
                lambda: (self.reset_handler(), []),
                None,
                [chatbot_ui],
                queue=False,
            )

            retry_btn.click(
                self.retry_handler, [chatbot_ui], [chatbot_ui, msg], queue=False
            )

        self.demo = demo
        return demo

    def launch(self, share=True, debug=True):
        if self.demo is None:
            self.build_interface()

        self.demo.launch(
            share=share,
            debug=debug,
            show_error=True,
            server_name=SERVER_HOST,
            server_port=SERVER_PORT,
            theme=gr.themes.Soft(),
        )


def create_interface(api_key=None):
    return GradioInterface(api_key=api_key)
