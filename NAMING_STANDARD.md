# 📐 BODHI-AI ECOSYSTEM NAMING & CONTRACT STANDARD (RFC-001)

> **Phạm vi:** Chuẩn mực đặt tên bắt buộc cho toàn bộ **5 Phân hệ (85+ repository)** thuộc hệ sinh thái Bodhi-AI (`100048777766367`).
> **Nguồn chân lý duy nhất (SSOT):** [`naming_registry.json`](naming_registry.json) — kiểm định tự động qua [`validate_registries.py`](validate_registries.py).

---

## 1. Quy Tắc Đặt Tên Repository (Cấp 1 — Phả Hệ & Phân Hệ)

1. **Định dạng ký tự:** chỉ dùng chữ thường `a-z`, chữ số `0-9` và dấu gạch ngang `-` (`kebab-case`). Cấm tuyệt đối dấu cách đầu/cuối trong tên thư mục hoặc tệp (nhất là `.github/workflows/`).
2. **Ngữ pháp Phả hệ Nút Tự Trị (`P1`, `P3`, `P4`, `P5`):**
   - Khuôn mẫu: **`[ROOT]-[ORGAN]-[GEN].[MUTANT]`** hoặc dạng đánh số tiến hóa:
     - **F0 (Tổ tiên gốc / Template):** đúng tên dòng họ (`seed`, `vault`, `nexus`, `monad`, `contract`, `refinery`, `atlas`, `distill`, `retina`, `olfactory`...).
     - **F1..F(1+N) — Nhân bản cùng chức năng (Mô hình A):** gắn số thứ tự 2 chữ số (`seed-01`, `vault-01..04`, `nexus-01..14`, `distill-01`, `refinery-01`, `atlas-01`, `monad-01..02`).
     - **Nhánh chuyên biệt / Lai tạo (Mô hình B — Luật Read-Only Donor):** **cấm ghi đè repo hiến mẫu gốc**, phải tạo repo mới với hậu tố chức năng/tiến hóa (`retina-evolved`, `seed-bodhi`, `seed-bodhi-02`, `nexus-forge`, `nexus-treasury`, `nexus-lottery`, `nexus-vault`).
3. **Ngữ pháp Trạm Nhà Máy Phần Mềm (`P2` — 28 Trạm):**
   - Đặt bằng **1 từ tiếng Anh ngắn, đơn chức năng** (`storage`, `console`, `open`, `tag`, `choice`, `medicine`, `investigation`, `manifest`, `review`, `cover`, `on`, `pilot`, `capsule`, `signal`, `clean`, `testing`, `verify`, `switch`, `quarantine`, `rollback`, `seal`, `release`, `monitor`), hoặc cụm chuyên khoa (`open-tree`, `open-dir`, `open-file`, `open-code`, `ecosystem-explorer`).

---

## 2. Căn Cước Vi Mô 5 Tầng (`tag_engine.py`)

Mọi thực thể mã nguồn khi đi qua trạm `open` → `tag` → `storage` đều được gán mã định danh bất biến 5 tầng:

| Tầng | Phạm vi | Mẫu định danh chuẩn | Ví dụ |
| :---: | :--- | :--- | :--- |
| **1** | Repository | `{r_root}-{r_branch}-g{r_gen}-00` | `retina-core-g0-00` |
| **2** | Thư mục | `dir-{TARGET_REPO}-{path_clean}-g{r_gen}` | `dir-retina-cells-g0` |
| **3** | Tệp tin | `file-{TARGET_REPO}-{path_clean}-g{r_gen}` | `file-retina-retina_engine_py-g0` |
| **4** | Class | `class-{TARGET_REPO}-{file_stem}-{class_name}` | `class-retina-conv_cell-ConvCell` |
| **5** | Hàm / Method | `fn-{TARGET_REPO}-{file_stem}-{func_name}` | `fn-retina-conv_cell-forward` |

---

## 3. Quy Tắc Đặt Tên Hợp Đồng, Tệp Lõi & Bot Commit

- **Contract ID (`contract.json` & `synapse_forward.json`):** `bodhi.<tên_nút_hoặc_dòng_họ>.v<phiên_bản>` *(vd: `bodhi.contract.v1`, `bodhi.atlas.v3.1`, `bodhi.distill-01.v1`, `bodhi.nexus-vault.v1`, `bodhi.olfactory.v2`, `bodhi.console.v2`, `bodhi.storage.v2`)*.
- **Tệp lõi bắt buộc trên mọi nút chuẩn:**
  - `contract.json` (khai báo `contract_id`, `genesis_root`, `derived_node`, `role`)
  - `kernel.py` (hoặc `<tên_trạm>_engine.py`)
  - `Dockerfile` (`FROM python:3.14-slim`, `PYTHONDONTWRITEBYTECODE=1`)
  - `.gitignore` (chặn `__pycache__/`, `*.pyc`)
  - `.github/workflows/node.yml` (hoặc `<tên>_lifecycle.yml` dùng `actions/checkout@v7`, `actions/setup-python@v7` Python `3.14`, khóa `concurrency`, Fast-Forward Reset `git reset origin/$TARGET_BRANCH`, `git push origin "HEAD:$TARGET_BRANCH"`)
  - `synapses/state.json` & `synapse_forward.json` (phát sóng Handshake ACK cho `atlas`)
- **Commit tự động của Bot:** luôn theo mẫu `<emoji> [<Tên Nút/Trạm>] <Mô tả ngắn> #(1+N) [skip ci]` — **bắt buộc có `[skip ci]`** để chặn vòng lặp CI vô tận.
