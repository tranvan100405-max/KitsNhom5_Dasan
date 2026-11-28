# Thư mục Mã nguồn Sơ đồ Hệ thống (`diagrams/`)
## DASAN Firmware Rollout Platform — KITS 2026 OJT (Nhóm 5)

Toàn bộ mã nguồn sơ đồ (`.dbml`, `.drawio`, `.mmd`) và ảnh xuất của dự án được gom tập trung và đặt tên thống nhất theo thứ tự **Số sơ đồ → Slide → Nội dung** tại thư mục `diagrams/` này, đáp ứng đủ **7/7 sơ đồ bắt buộc (Bước 1 & Bước 2)** cùng **2 sơ đồ mở rộng** trong `KITS2026_OJT2_Assignments.pdf`.

| # | Yêu cầu đề bài | Slide | Phụ trách | File trong `diagrams/` |
| :-: | :--- | :-: | :-: | :--- |
| **01** | **Bước 1 — Domain & Data Model (ERD đầy đủ)** | Slide 4 | **Nguyễn Trí Dũng (A)** | `01_slide04_erd_full.dbml` · `.mmd` · `.png` |
| **01b** | **Bước 1 — ERD rút gọn (Chỉ giữ PK & FK)** | Slide 4 | **Nguyễn Trí Dũng (A)** | `01b_slide04_erd_pk_fk.dbml` · `.mmd` |
| **02** | **Bước 2 #1 — Component / System Architecture** | Slide 5 | **Trần Nam Hải (B)** | `02_slide05_system_architecture.mmd` · `.drawio` |
| **03** | **Bước 2 #2 — Sequence: Firmware Release & Approval** | Slide 6 | **Nguyễn Trí Dũng (A)** | `03_slide06_seq_firmware_release.mmd` · `.drawio` · `.png` |
| **04** | **Bước 2 #3 — Sequence: Campaign Rollout & Waves** | Slide 7 | **Trần Đức Văn (C)** | `04_slide07_seq_campaign_rollout.mmd` · `.drawio` |
| **05** | **Bước 2 #4 — Sequence: Device Check-in & Update** | Slide 5 / 7 | **Trần Nam Hải (B)** | `05_slide07_seq_device_checkin.mmd` · `.drawio` |
| **06** | **Bước 2 #5 — State / Activity: Campaign Lifecycle** | Slide 8 *(Trái)* | **Trần Đức Văn (C)** | `06_slide08_state_campaign_lifecycle.mmd` · `.drawio` |
| **07** | **Bước 2 #6 — State Machine: Device Task Lifecycle** | Slide 8 *(Phải)* | **Trần Nam Hải (B)** | `07_slide08_state_device_task_lifecycle.mmd` · `.drawio` |
| **08** | **Mở rộng — Dual-Bank A/B & Hardware Watchdog** | Slide 9 | **Trần Nam Hải (B)** | `08_slide09_dual_bank_watchdog.mmd` · `.drawio` |
| **09** | **Mở rộng — AI Error Log Classifier Pipeline** | Slide 13 | **Nguyễn Trọng Hiếu (D)** | `09_slide13_ai_log_classifier_flow.mmd` · `.drawio` |

### Tài nguyên minh họa 3D (dùng cho `docs/member-d/build_pptx.py`)
- `hero_router_3d.jpg` — Minh họa thiết bị mạng 3D (Slide 1 & Slide 2)
- `ai_bot_3d.jpg` — Minh họa trợ lý AI 3D (Slide 13 & Slide 16)
