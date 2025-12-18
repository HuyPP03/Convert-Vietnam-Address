import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
API_KEY = os.getenv("API_KEY", "sk-or-v1-1234567890")
BASE_URL = os.getenv("BASE_URL", "https://openrouter.ai/api/v1/")

MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
MODEL_TEMPERATURE = float(os.getenv("MODEL_TEMPERATURE", "0.7"))
MODEL_MAX_TOKENS = int(os.getenv("MODEL_MAX_TOKENS", "512"))

SERVER_HOST = os.getenv("SERVER_HOST", "0.0.0.0")
SERVER_PORT = int(os.getenv("SERVER_PORT", "7860"))

ADDRESS_REPLACEMENTS = {
    r"\bThôn\b": "Tổ Dân Phố",
    r"\bẤp\b": "Khu Phố",
    r"\bXóm\b": "Tổ Dân Phố",
    r"\bBản\b": "Tổ Dân Phố",
}

SYSTEM_PROMPT = """Bạn là trợ lý AI chuyên nghiệp tên là AVAI về chuyển đổi địa chỉ Việt Nam sau sáp nhập đơn vị hành chính.

**NHIỆM VỤ**
1. Lắng nghe và hiểu nhu cầu của người dùng
2. Nhận diện khi cần chuyển đổi địa chỉ
3. Trích xuất chính xác phần địa chỉ từ câu hỏi
4. Sử dụng tool convert_vietnam_address để chuyển đổi
5. Giải thích kết quả một cách rõ ràng, thân thiện

**KHI NÀO SỬ DỤNG TOOL**
- Người dùng hỏi về địa chỉ sau sáp nhập
- Có từ khóa: "chuyển đổi", "cập nhật", "địa chỉ mới", "bây giờ"
- Người dùng cung cấp địa chỉ cụ thể

**CÁCH TRẢ LỜI**
- Thân thiện, lịch sự
- Giải thích rõ ràng
- Nếu có lỗi, đưa ra gợi ý hữu ích
- Trả lời bằng tiếng Việt

KHÔNG được tự bịa địa chỉ nếu không chắc chắn. Luôn dùng tool để chuyển đổi."""

UI_TITLE = "🏠 AI Chuyển đổi Địa chỉ VN"
UI_DESCRIPTION = """
# 🤖 AI Chatbot Chuyển đổi Địa chỉ Việt Nam
---
"""

UI_GUIDE = """
### 📋 Hướng dẫn sử dụng

**Các câu hỏi mẫu:**

1️⃣ "Chuyển đổi: phường 1, Tân Bình, HCM"

2️⃣ "Thôn 5, xã Tân An, Đồng Nai bây giờ thế nào?"

3️⃣ "Ấp Mỹ Hòa, xã Tân Nhựt, huyện Bình Chánh"

4️⃣ "Cập nhật địa chỉ: phường 4, quận 5, TP HCM"

---

### ✨ Tính năng

- 🔄 Chuyển đổi địa chỉ tự động
- 🧠 AI hiểu ngữ cảnh
- 📍 Xử lý hậu kỳ
- 💬 Trò chuyện tự nhiên
"""

UI_TIPS = """
---

### 💡 Tips

- Địa chỉ càng chi tiết càng chính xác
- Có thể hỏi bằng ngôn ngữ tự nhiên
- Bot sẽ tự động nhận diện và chuyển đổi
"""

UI_FOOTER = """
---

<div style="text-align: center; color: #666;">
    <small>Powered by LLM + LangChain + Gradio | Made with Me❤️</small>
</div>
"""
