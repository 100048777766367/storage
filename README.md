# 📦 BODHI SOVEREIGN STORAGE VAULT (`100048777766367/storage`)

> **Vai trò:** Tổng Kho Tri Thức, Nguồn Chân Lý Duy Nhất (SSOT) về Chuẩn Đặt Tên, 9 Tệp Thiết Lập Dòng Họ, 12 Mẫu Khởi Sinh (`templates/`) & Kho Căn Cước Vi Mô (`micro_passports/`).

---

## 1. Hiến Pháp Đặt Tên & Từ Điển Định Danh Gốc
- Xem quy chuẩn đầy đủ tại **[`NAMING_STANDARD.md`](NAMING_STANDARD.md)** (RFC-001).
- **[`naming_registry.json`](naming_registry.json):** Đã hoàn thiện đầy đủ **61 từ khóa định danh chuẩn** phủ trọn cả **5 Phân hệ Bodhi (85+ nút)** và các khối cấu tạo nội repo (`engine`, `kernel`, `cell`, `synapse`, `receptor`, `actuator`, `organ`, `passport`).

## 2. Danh Mục 9 Tệp Thiết Lập (Setup Registries)
| # | Tệp Registry | Vai trò |
| :---: | :--- | :--- |
| 1 | `naming_registry.json` | Từ điển định danh 61 từ khóa gốc của toàn hệ sinh thái |
| 2 | `tree_registry.json` | Quy chuẩn cấu trúc cây thư mục nút mạng |
| 3 | `dir_registry.json` | Nhãn ngữ nghĩa cho các thư mục lõi (`cells`, `receptors`, `synapses`, `cortex`, `organs`...) |
| 4 | `file_registry.json` | Ánh xạ phần mở rộng ngôn ngữ & luật vai trò tệp cho `tag` |
| 5 | `code_registry.json` | Khuôn mẫu phân tích AST class/hàm cho `open-code` |
| 6 | `catalog_registry.json` | Kệ hàng siêu thị linh kiện (`SHELF_ENGINE`, `SHELF_RECEPTORS`, `SHELF_CELLS`...) |
| 7 | `combos_registry.json` | Công thức tổ hợp nguyên mẫu (`retina`, `neuron`, `homeostasis`...) |
| 8 | `customer_loyalty.json` | Sổ theo dõi mức độ gắn kết khách hàng / nút tiêu thụ |
| 9 | `l2_experience_ledger.json` | Sổ cái đánh giá kinh nghiệm tầng L2 giữa các trạm |

## 3. Kiểm Định Tự Động & Tích Hợp Mạng
- **Trình kiểm định:** `python -B validate_registries.py` (tự động chạy trên GitHub Actions `Python 3.14` + `checkout@v7` mỗi khi có thay đổi).
- **Sóng giao cảm:** phát `synapse_forward.json` (`bodhi.storage.v2`) với dấu vân tay SHAKE-256 toàn bộ kho registry cho **Bodhi-Atlas v3.1**.
- **Đối tác dây chuyền:** `open` (`open-tree`, `open-dir`, `open-file`, `open-code`) → `tag` → **`storage`** → `choice` / `medicine` / `on` / `console`.
