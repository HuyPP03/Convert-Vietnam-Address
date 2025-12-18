import re
from langchain.tools import tool
from src.config import ADDRESS_REPLACEMENTS
from vietnamadminunits import convert_address


@tool
def convert_vietnam_address(address: str) -> str:
    """Chuyển đổi địa chỉ Việt Nam theo định dạng mới sau sáp nhập đơn vị hành chính."""
    try:
        result = convert_address(address)

        result_str = str(result)
        replacements = {
            r"\bThôn\b": "Tổ Dân Phố",
            r"\bẤp\b": "Khu Phố",
            r"\bXóm\b": "Tổ Dân Phố",
            r"\bBản\b": "Tổ Dân Phố",
        }

        for pattern, replacement in replacements.items():
            result_str = re.sub(pattern, replacement, result_str, flags=re.IGNORECASE)

        return f"✅ Chuyển đổi thành công!\n📍 Địa chỉ cũ: {address}\n📍 Địa chỉ mới: {result_str}"

    except Exception as e:
        return f"❌ Không thể chuyển đổi địa chỉ: {address}\n🔍 Lỗi: {str(e)}\n💡 Gợi lòng kiểm tra lại định dạng địa chỉ"


def get_address_tools():
    return [convert_vietnam_address]
