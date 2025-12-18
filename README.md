# 🏠 AI Chuyển đổi Địa chỉ Việt Nam

> Ứng dụng AI chatbot thông minh giúp chuyển đổi địa chỉ Việt Nam theo đơn vị hành chính mới sau sáp nhập

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Gradio](https://img.shields.io/badge/Gradio-6.1.0+-orange.svg)](https://gradio.app/)
[![LangChain](https://img.shields.io/badge/LangChain-1.2.0+-green.svg)](https://python.langchain.com/)

## 📋 Mục lục

- [Giới thiệu](#-giới-thiệu)
- [Tính năng](#-tính-năng)
- [Cài đặt](#-cài-đặt)
- [Cấu hình](#️-cấu-hình)
- [Sử dụng](#-sử-dụng)
- [Cấu trúc dự án](#-cấu-trúc-dự-án)
- [Công nghệ sử dụng](#-công-nghệ-sử-dụng)
- [Ví dụ](#-ví-dụ)
- [Lưu ý](#-lưu-ý)
- [Đóng góp](#-đóng-góp)
- [Giấy phép](#-giấy-phép)

## 🌟 Giới thiệu

**AI Chuyển đổi Địa chỉ Việt Nam** là một ứng dụng chatbot thông minh được xây dựng để giúp người dùng dễ dàng chuyển đổi địa chỉ Việt Nam theo đơn vị hành chính mới sau quá trình sáp nhập. Ứng dụng sử dụng AI để hiểu ngôn ngữ tự nhiên và tự động nhận diện địa chỉ cần chuyển đổi.

### 🎯 Mục đích

- Hỗ trợ người dân cập nhật địa chỉ mới sau sáp nhập hành chính
- Giúp các doanh nghiệp cập nhật cơ sở dữ liệu địa chỉ khách hàng
- Đơn giản hóa việc tra cứu và chuyển đổi địa chỉ

## ✨ Tính năng

### 🔄 Chuyển đổi địa chỉ thông minh
- Tự động chuyển đổi địa chỉ cũ sang địa chỉ mới
- Hỗ trợ xử lý hậu kỳ (Thôn → Tổ Dân Phố, Ấp → Khu Phố, v.v.)
- Kiểm tra và xác thực địa chỉ

### 🧠 AI hiểu ngữ cảnh
- Hiểu câu hỏi bằng ngôn ngữ tự nhiên
- Tự động nhận diện khi cần chuyển đổi địa chỉ
- Trích xuất chính xác phần địa chỉ từ câu hỏi

### 💬 Giao diện thân thiện
- Giao diện Gradio hiện đại, dễ sử dụng
- Hỗ trợ trò chuyện liên tục
- Có chức năng thử lại và xóa lịch sử
- Có thể chia sẻ link public

### 🚀 Hiệu suất cao
- Sử dụng LangChain Agent để xử lý thông minh
- Tích hợp với API OpenRouter (hỗ trợ nhiều mô hình LLM)
- Xử lý nhanh chóng và chính xác

## 🔧 Cài đặt

### Yêu cầu hệ thống

- Python >= 3.10
- Hệ điều hành: Linux, macOS, Windows
- Kết nối internet (để sử dụng API LLM)

### Cài đặt với UV (Khuyến nghị)

UV là công cụ quản lý package Python hiện đại, nhanh hơn pip.

```bash
# 1. Clone repository
git clone <repository-url>
cd "Convert Vietnam Address"

# 2. Cài đặt UV (nếu chưa có)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 3. Cài đặt dependencies
uv sync
```

### Cài đặt với pip

```bash
# 1. Clone repository
git clone <repository-url>
cd "Convert Vietnam Address"

# 2. Tạo virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# hoặc
.venv\Scripts\activate  # Windows

# 3. Cài đặt dependencies
pip install -r requirements.txt
```

## ⚙️ Cấu hình

### Tạo file .env

Tạo file `.env` trong thư mục gốc của dự án với nội dung:

```env
# API Configuration (Bắt buộc)
API_KEY=sk-or-v1-your-api-key-here
BASE_URL=https://openrouter.ai/api/v1/

# Model Configuration (Tùy chọn)
MODEL_NAME=gpt-4o-mini
MODEL_TEMPERATURE=0.7
MODEL_MAX_TOKENS=512

# Server Configuration (Tùy chọn)
SERVER_HOST=0.0.0.0
SERVER_PORT=7860
```

### Lấy API Key

1. Truy cập [OpenRouter](https://openrouter.ai/)
2. Đăng ký/Đăng nhập tài khoản
3. Vào **Keys** và tạo API key mới
4. Copy API key và dán vào file `.env`

### Các mô hình LLM được hỗ trợ

Bạn có thể thay đổi `MODEL_NAME` trong file `.env` để sử dụng các mô hình khác:

- `gpt-4o-mini` (Khuyến nghị - nhanh, rẻ)
- `gpt-4o`
- `gpt-4-turbo`
- `claude-3.5-sonnet`
- `gemini-pro`
- Và nhiều mô hình khác...

Xem danh sách đầy đủ tại: [OpenRouter Models](https://openrouter.ai/models)

## 🚀 Sử dụng

### Chạy ứng dụng

```bash
# Với UV
uv run main.py

# Với Python thường
python main.py
```

### Truy cập ứng dụng

Sau khi chạy, bạn sẽ thấy:

```
* Running on local URL:  http://0.0.0.0:7860
* Running on public URL: https://xxxxx.gradio.live
```

- **Local URL**: Truy cập trên máy của bạn
- **Public URL**: Chia sẻ cho người khác (link có hiệu lực trong 1 tuần)

### Cách sử dụng chatbot

1. Mở trình duyệt và truy cập URL
2. Nhập câu hỏi hoặc địa chỉ cần chuyển đổi
3. Nhấn **Gửi** hoặc **Enter**
4. Xem kết quả chuyển đổi

## 📁 Cấu trúc dự án

```
Convert Vietnam Address/
├── main.py                      # File chính để chạy ứng dụng
├── pyproject.toml              # Cấu hình dependencies (UV)
├── README.md                   # Tài liệu hướng dẫn
├── .env                        # Cấu hình API key (không commit)
├── .gitignore                  # Loại trừ files không cần thiết
├── .python-version             # Phiên bản Python
├── uv.lock                     # Lock file dependencies (UV)
└── src/
    ├── __init__.py
    ├── config.py               # Cấu hình toàn bộ ứng dụng
    ├── chatbot/
    │   ├── __init__.py
    │   └── bot.py              # Logic chatbot AI
    ├── tools/
    │   ├── __init__.py
    │   └── address_converter.py # Tool chuyển đổi địa chỉ
    └── ui/
        ├── __init__.py
        └── interface.py        # Giao diện Gradio
```

### Mô tả các module chính

#### `main.py`
Entry point của ứng dụng, khởi tạo và chạy Gradio interface.

#### `src/config.py`
Chứa tất cả cấu hình:
- API configuration
- Model settings
- Server configuration
- UI texts và prompts
- Address replacement rules

#### `src/chatbot/bot.py`
Logic chatbot sử dụng LangChain:
- Khởi tạo LLM agent
- Quản lý conversation history
- Xử lý chat messages

#### `src/tools/address_converter.py`
Tool chuyển đổi địa chỉ:
- Sử dụng thư viện `vietnamadminunits`
- Xử lý hậu kỳ (replacement rules)
- Error handling

#### `src/ui/interface.py`
Giao diện Gradio:
- Build UI components
- Handle user interactions
- Connect với chatbot

## 🛠 Công nghệ sử dụng

### Core Technologies

| Công nghệ | Phiên bản | Mô tả |
|-----------|-----------|-------|
| **Python** | 3.10+ | Ngôn ngữ lập trình chính |
| **Gradio** | 6.1.0+ | Framework xây dựng UI web |
| **LangChain** | 1.2.0+ | Framework phát triển LLM applications |
| **PyTorch** | 2.9.1+ | Deep learning framework |
| **Transformers** | 4.57.3+ | Thư viện NLP của Hugging Face |

### Supporting Libraries

| Thư viện | Mục đích |
|----------|----------|
| **vietnamadminunits** | Chuyển đổi địa chỉ VN |
| **langchain-openai** | Tích hợp OpenAI/OpenRouter API |
| **python-dotenv** | Quản lý environment variables |
| **accelerate** | Tăng tốc training/inference |
| **bitsandbytes** | Quantization cho models |

## 💡 Ví dụ

### Ví dụ 1: Chuyển đổi địa chỉ cơ bản

**Input:**
```
Chuyển đổi địa chỉ: phường 1, quận Tân Bình, TP Hồ Chí Minh
```

**Output:**
```
✅ Chuyển đổi thành công!
📍 Địa chỉ cũ: phường 1, quận Tân Bình, TP Hồ Chí Minh
📍 Địa chỉ mới: phường 1, quận Tân Bình, Thành phố Hồ Chí Minh
```

### Ví dụ 2: Chuyển đổi với xử lý hậu kỳ

**Input:**
```
Thôn 5, xã Tân An, huyện Vĩnh Cửu, tỉnh Đồng Nai bây giờ thế nào?
```

**Output:**
```
✅ Chuyển đổi thành công!
📍 Địa chỉ cũ: Thôn 5, xã Tân An, huyện Vĩnh Cửu, tỉnh Đồng Nai
📍 Địa chỉ mới: Tổ Dân Phố 5, xã Tân An, huyện Vĩnh Cửu, tỉnh Đồng Nai
```

### Ví dụ 3: Câu hỏi tự nhiên

**Input:**
```
Ấp Mỹ Hòa, xã Tân Nhựt, huyện Bình Chánh sau sáp nhập là gì?
```

**Output:**
```
✅ Chuyển đổi thành công!
📍 Địa chỉ cũ: Ấp Mỹ Hòa, xã Tân Nhựt, huyện Bình Chánh
📍 Địa chỉ mới: Khu Phố Mỹ Hòa, xã Tân Nhựt, huyện Bình Chánh
```

### Ví dụ 4: Trò chuyện tự nhiên

**Input:**
```
Xin chào! Tôi cần cập nhật địa chỉ phường 4, quận 5, TP HCM
```

**Output:**
```
Xin chào! Tôi sẽ giúp bạn chuyển đổi địa chỉ này.

✅ Chuyển đổi thành công!
📍 Địa chỉ cũ: phường 4, quận 5, TP HCM
📍 Địa chỉ mới: phường 4, quận 5, Thành phố Hồ Chí Minh
```

## ⚠️ Lưu ý

### Bảo mật

- **KHÔNG** commit file `.env` lên Git
- **KHÔNG** chia sẻ API key công khai
- Sử dụng `.gitignore` để loại trừ các file nhạy cảm

### Hiệu suất

- Thời gian xử lý phụ thuộc vào:
  - Tốc độ API LLM
  - Độ phức tạp của câu hỏi
  - Kết nối internet
- Khuyến nghị sử dụng mô hình `gpt-4o-mini` cho tốc độ tối ưu

### Chi phí

- Sử dụng API OpenRouter có tính phí theo token
- `gpt-4o-mini`: ~$0.15/1M input tokens, ~$0.6/1M output tokens
- Xem giá chi tiết: [OpenRouter Pricing](https://openrouter.ai/pricing)

### Giới hạn

- Độ chính xác phụ thuộc vào:
  - Chất lượng dữ liệu địa chỉ đầu vào
  - Database của thư viện `vietnamadminunits`
  - Khả năng hiểu ngữ cảnh của LLM
- Một số địa chỉ hiếm hoặc mới có thể không được chuyển đổi chính xác

## 🤝 Đóng góp

Chúng tôi hoan nghênh mọi đóng góp! Nếu bạn muốn đóng góp:

1. Fork repository
2. Tạo branch mới (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Tạo Pull Request

### Các cải tiến có thể đóng góp

- [ ] Hỗ trợ thêm các loại địa chỉ đặc biệt
- [ ] Cải thiện UI/UX
- [ ] Thêm tính năng export kết quả
- [ ] Hỗ trợ batch conversion (nhiều địa chỉ cùng lúc)
- [ ] Thêm API endpoint cho tích hợp
- [ ] Hỗ trợ đa ngôn ngữ
- [ ] Tối ưu hóa hiệu suất
- [ ] Viết tests

## 📄 Giấy phép

Dự án này được phân phối theo giấy phép MIT. Xem file `LICENSE` để biết thêm chi tiết.

## 📞 Liên hệ

Nếu bạn có câu hỏi hoặc gặp vấn đề, vui lòng:

- Tạo [Issue](https://github.com/yourusername/convert-vietnam-address/issues) trên GitHub
- Gửi email: your.email@example.com

## 🙏 Cảm ơn

Dự án này sử dụng các thư viện và công cụ tuyệt vời:

- [Gradio](https://gradio.app/) - Giao diện web dễ dàng
- [LangChain](https://python.langchain.com/) - Framework LLM mạnh mẽ
- [OpenRouter](https://openrouter.ai/) - API gateway cho nhiều LLM
- [vietnamadminunits](https://github.com/kentuong/vietnamadminunits) - Dữ liệu địa chỉ VN
- [UV](https://github.com/astral-sh/uv) - Package manager hiện đại

---

<div align="center">

**Made with ❤️ by [Your Name]**

⭐ Nếu thấy hữu ích, hãy cho dự án một ngôi sao!

</div>

