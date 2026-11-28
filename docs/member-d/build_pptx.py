#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_pptx.py — Thiết kế chuyên nghiệp 16 Slide phong cách Cosmic Neon Glassmorphism.

Kết hợp trực tiếp phong cách thiết kế từ ảnh mẫu của người dùng (nền vũ trụ Indigo-Violet sâu,
vòng quỹ đạo phát sáng, nhân vật/thiết bị 3D Isometric, thẻ kính mờ viền Neon, con số KPI lớn
kiểu Slide RESULT) với đúng 16 Slide bắt buộc trong Bước 5 đề bài DASAN Vietnam.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from pptx_cosmic_theme import (
    C_AMBER,
    C_BG_DEEP,
    C_CORAL,
    C_CYAN,
    C_ICE,
    C_LAVENDER,
    C_MINT,
    C_MUTED,
    C_PURPLE,
    C_TEXT,
    C_WHITE,
    SLIDE_H,
    SLIDE_W,
    CosmicSlide,
)

ROOT = Path(__file__).resolve().parents[2]
OUT_PPTX = ROOT / "DASAN_OJT1_Group5_Presentation.pptx"
DIAGRAMS = ROOT / "diagrams"


def build_16_slides() -> list[CosmicSlide]:
    slides: list[CosmicSlide] = []
    router_img = DIAGRAMS / "hero_router_3d.jpg"
    bot_img = DIAGRAMS / "ai_bot_3d.jpg"
    erd_img = DIAGRAMS / "erd.png"
    seq1_img = DIAGRAMS / "sequence_release.png"

    # =========================================================================
    # SLIDE 1: TRANG BÌA (NHÓM 5 · 4 THÀNH VIÊN · TÊN ĐỀ TÀI · DASAN VIETNAM)
    # =========================================================================
    s = CosmicSlide()
    s.draw_cosmic_backdrop(seed=1)
    # Hàng huy hiệu đỉnh: NHÓM 5 + DOANH NGHIỆP DASAN VIETNAM
    s.add_rich_box(
        0.65, 0.52, 1.75, 0.42,
        [[("NHÓM 5", 12.5, C_BG_DEEP, True, "Segoe UI Black")]],
        align="ctr", valign="ctr", fill_hex=C_CYAN, fill_alpha=95,
        geom="roundRect", adj=50000, spc_after_pt=0,
    )
    s.add_rich_box(
        2.55, 0.52, 4.95, 0.42,
        [[("DOANH NGHIỆP: DASAN VIETNAM", 11.5, C_AMBER, True, "Segoe UI Black")]],
        align="ctr", valign="ctr", fill_hex="162068", fill_alpha=82,
        line_hex=C_AMBER, line_pt=1.2, geom="roundRect", adj=50000, spc_after_pt=0,
    )

    # Tên đề tài nổi bật chuẩn Cosmic Hero
    s.add_rich_box(
        0.65, 1.06, 7.25, 0.34,
        [[("TÊN ĐỀ TÀI · 2026 KITS HANOI (SW DEVELOPER TRACK)", 10.5, C_CYAN, True)]],
        spc_after_pt=0,
    )
    s.add_rich_box(
        0.62, 1.38, 7.35, 1.88,
        [
            [("THIẾT KẾ HỆ THỐNG", 32, C_WHITE, True, "Segoe UI Black")],
            [("NỀN TẢNG TRIỂN KHAI", 28, C_CYAN, True, "Segoe UI Black")],
            [("CẬP NHẬT FIRMWARE", 28, C_MINT, True, "Segoe UI Black")],
        ],
        line_spc_pct=104, spc_after_pt=2, text_glow_hex="2563EB",
    )
    s.add_rich_box(
        0.65, 3.28, 7.15, 0.56,
        [[("Firmware Rollout Platform — System Design cho 100.000+ thiết bị mạng Switch, Router & ONT/ONU của nhà mạng ISP", 11.5, C_ICE, False)]],
        line_spc_pct=116, spc_after_pt=0,
    )

    # Khung kính mờ giới thiệu 4 Thành viên Nhóm 5 (khớp phân công A · B · C · D)
    s.add_shape(
        0.65, 3.96, 7.20, 2.48, geom="roundRect", adj=4500,
        grad_stops=[(0, "212B7E", 68), (100, "111649", 56)],
        line_hex=C_CYAN, line_pt=1.3, line_alpha=85, glow_hex=C_CYAN,
    )
    s.add_rich_box(
        0.85, 4.04, 6.80, 0.36,
        [[("THÀNH VIÊN NHÓM 5", 11.8, C_CYAN, True, "Segoe UI Black")]],
        valign="ctr", spc_after_pt=0,
    )
    members_cover = [
        ("A", "Nguyễn Trí Dũng", "Domain & Data · ERD & Release", C_CYAN),
        ("B", "Trần Nam Hải", "Edge Protocol · Device & REST API", "60A5FA"),
        ("C", "Trần Đức Văn", "Campaign Engine · Canary & Lock", C_MINT),
        ("D", "Nguyễn Trọng Hiếu", "Scale ×10 · Security · AI & Rollback", C_PURPLE),
    ]
    for idx, (m_no, m_name, m_role, m_col) in enumerate(members_cover):
        mx = 0.85 + (idx % 2) * 3.42
        my = 4.48 + (idx // 2) * 0.90
        s.add_shape(
            mx, my, 3.26, 0.78, geom="roundRect", adj=12000,
            fill_hex="162068", fill_alpha=78, line_hex=m_col, line_pt=1.2,
        )
        s.add_rich_box(
            mx + 0.10, my + 0.17, 0.42, 0.42,
            [[(m_no, 10.5, C_BG_DEEP, True, "Segoe UI Black")]],
            align="ctr", valign="ctr", pad_in=0.01,
            fill_hex=m_col, fill_alpha=95, geom="roundRect", adj=50000, spc_after_pt=0,
        )
        s.add_rich_box(
            mx + 0.58, my + 0.06, 2.58, 0.66,
            [
                [(m_name, 12.2, C_WHITE, True, "Segoe UI")],
                [(m_role, 8.8, C_ICE, False, "Segoe UI")],
            ],
            valign="ctr", pad_in=0.02, line_spc_pct=108, spc_after_pt=0.5,
        )

    if router_img.exists():
        s.add_framed_image(router_img, 8.15, 0.92, 4.60, 5.52, white_mat=False, accent=C_PURPLE,
                           caption="DASAN VietNam · Zero-Brick · Canary Waves · 20 Gbps CDN")

    s.add_rich_box(
        0.65, 6.66, 12.10, 0.42,
        [[("NHÓM 5  ·  Doanh nghiệp: DASAN VietNam  |  Thời lượng: 10 phút trình bày + 3–5 phút Hỏi đáp (Q&A)  |  Slide 01 / 16", 10.5, C_MUTED, True)]],
        valign="ctr", spc_after_pt=0,
    )
    slides.append(s)

    # =========================================================================
    # SLIDE 2: PROBLEM STATEMENT, GOALS & SCOPE (MINH HỌA + LƯỚI 2x2)
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(2, "Problem Statement, Goals & System Scope",
                  "Chuyển đổi từ cập nhật thủ công bằng Excel sang nền tảng điều phối phân đợt an toàn",
                  "Nguyễn Trọng Hiếu", C_PURPLE)
    if router_img.exists():
        s.add_framed_image(router_img, 0.48, 1.25, 3.55, 3.70, white_mat=False, accent=C_CYAN)
    s.add_kpi_card(
        0.48, 5.12, 3.55, 1.82,
        "100.000",
        "Edge Devices (ONT / Router / Switch)",
        "Phân bố tại 30 ISP · Bắt buộc bảo toàn kết nối dịch vụ của khách hàng",
        accent=C_CORAL,
    )
    s.add_glass_card(4.25, 1.25, 4.22, 2.75, "Pain Points (Bất cập hiện tại)", [
        ("Manual Operation:", "Kỹ sư tải file lẻ từng thiết bị, theo dõi tiến độ thủ công qua Excel."),
        ("Large Blast Radius:", "1 bản firmware lỗi đẩy đồng loạt gây mất kết nối hàng nghìn hộ dân."),
        ("Bricking Risk:", "Lỗi ghi Flash làm treo máy, tốn chi phí cử kỹ thuật viên tới hiện trường."),
    ], accent=C_CORAL, badge="01")

    s.add_glass_card(8.65, 1.25, 4.20, 2.75, "Design Goals (Mục tiêu cốt lõi)", [
        ("Zero-Brick Hardware:", "Giữ nguyên bản cũ ở Bank A cho tới khi Bank B verify thành công."),
        ("Canary Rollout:", "Chia đợt 1% → 10% → 50% → 100% kèm cơ chế Auto-Pause tự động."),
        ("High Scale & Audit:", "Offload 20 Gbps sang CDN; Four-Eyes Approval & lưu Audit Trail."),
    ], accent=C_MINT, badge="02")

    s.add_glass_card(4.25, 4.20, 4.22, 2.75, "In-Scope (Phạm vi thiết kế)", [
        ("Release Governance:", "Upload SHA-256, Four-Eyes Approval, Deprecate & Compatibility check."),
        ("Rollout & Edge Agent:", "Pull Check-in, Download Semaphore, Maintenance Window & Rollback."),
        ("Advisory AI:", "Gom nhóm Error Logs & gợi ý tham khảo qua Strict JSON Schema."),
    ], accent=C_CYAN, badge="03")

    s.add_glass_card(8.65, 4.20, 4.20, 2.75, "Out-of-Scope & Assumptions", [
        ("Out-of-Scope:", "Không lập trình C Bootloader; không thay thế ACS cấu hình VLAN/VoIP."),
        ("Human-in-the-Loop:", "AI chỉ hỗ trợ tham khảo, không có quyền gọi Pause, Abort hay Rollback."),
        ("Assumptions:", "Thiết bị sau NAT/Firewall, Pull check-in 5 phút/lần, firmware ~50 MB."),
    ], accent=C_AMBER, badge="04")
    slides.append(s)

    # =========================================================================
    # SLIDE 3: ACTORS, USE CASES & DOMAIN GLOSSARY
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(3, "System Actors, Use Cases & Domain Glossary",
                  "Tách biệt 2 miền xác thực (Web JWT vs. Device HMAC) & áp dụng Least Privilege",
                  "Nguyễn Trí Dũng", C_CYAN)
    s.add_glass_table(
        0.48, 1.25,
        col_widths=[1.55, 1.25, 2.55, 2.15],
        row_h=0.92,
        headers=["Actor", "Auth", "Use Cases chính", "Ràng buộc quyền hạn"],
        rows=[
            [("DEVELOPER", C_CYAN, True), ("JWT Bearer", C_TEXT, False),
             ("Upload gói .bin + metadata + SHA-256", C_WHITE, False), ("Không tự approve & không chạy rollout", C_CORAL, False)],
            [("QA ENGINEER", C_MINT, True), ("JWT Bearer", C_TEXT, False),
             ("Kiểm thử & phê duyệt độc lập (/approve)", C_WHITE, False), ("Four-Eyes: Cấm duyệt bản tự upload", C_CORAL, False)],
            [("OPERATOR", C_AMBER, True), ("JWT Bearer", C_TEXT, False),
             ("Tạo & điều khiển Campaign, xem Dashboard", C_WHITE, False), ("Chỉ được chọn bản đã APPROVED", C_ICE, False)],
            [("SYSTEM ADMIN", C_PURPLE, True), ("JWT Bearer", C_TEXT, False),
             ("Thu hồi bản lỗi (/deprecate), đọc Audit", C_WHITE, False), ("Tách biệt khỏi quyền upload/rollout", C_ICE, False)],
            [("EDGE DEVICE\n(100k ONT/ONU)", C_LAVENDER, True), ("HMAC-SHA256\n/ mTLS", C_MINT, True),
             ("Pull check-in 5', tải CDN, flash Bank B", C_WHITE, False), ("Chỉ gọi 2 endpoint /device-agent/*", C_CORAL, False)],
        ],
        header_accent=C_CYAN,
        font_pt=10.0,
    )
    s.add_glass_card(8.15, 1.25, 4.70, 5.52, "Domain Glossary (Thuật ngữ chuẩn)", [
        ("ONT / ONU:", "Thiết bị đầu cuối quang tại nhà thuê bao, nằm sau NAT/Firewall ISP."),
        ("Pull Check-in:", "Thiết bị chủ động báo danh hỏi việc mỗi 300s ± 30s Random Jitter."),
        ("Four-Eyes Approval:", "Phê duyệt 2 người độc lập: QA duyệt ≠ Developer tải lên."),
        ("Canary Rollout:", "Triển khai thăm dò theo đợt 1% → 10% → 50% → 100% + Soak Time."),
        ("Auto-Pause:", "Tự động tạm dừng khi FailureRate vượt ngưỡng (N ≥ 50, độc lập AI)."),
        ("Dual-Bank A/B:", "Ghi bản mới vào Bank B; lỗi boot 3 lần Watchdog tự về Bank A."),
    ], accent=C_PURPLE, body_pt=10.8, spc_after=5.8)
    slides.append(s)

    # =========================================================================
    # SLIDE 4: ERD RÚT GỌN (CHỈ GIỮ PK & FK) + GIẢI TRÌNH ĐẦY ĐỦ 5 CÂU HỎI BƯỚC 1
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(4, "Mô hình ERD (PK / FK) & Giải trình 5 Câu hỏi Bước 1",
                  "Bản ERD rút gọn chỉ giữ tên Khóa chính / Khóa ngoại (erd_pk_fk.*) giúp quan sát trực quan 17 quan hệ",
                  "Nguyễn Trí Dũng", C_CYAN)

    # Khung Trái: Sơ đồ ERD Vector 9 Bảng (Chỉ giữ PK & FK — 0 đường cắt bảng)
    s.add_shape(
        0.36, 1.15, 5.22, 5.98, geom="roundRect", adj=3200,
        grad_stops=[(0, "141D5E", 76), (100, "0B1038", 68)],
        line_hex=C_CYAN, line_pt=1.35, line_alpha=88, glow_hex=C_CYAN,
    )
    # Vẽ 17 đường nối quan hệ PK -> FK trước để nằm gọn dưới mép bảng
    s.add_erd_wire([(2.22, 1.65), (2.00, 1.65)], C_MUTED)                                               # members -> audit_logs
    s.add_erd_wire([(2.75, 1.905), (2.75, 2.48)], C_CYAN)                                               # members -> fw.uploadedBy
    s.add_erd_wire([(3.20, 1.905), (3.20, 2.48)], C_PURPLE)                                             # members -> fw.approvedBy
    s.add_erd_wire([(2.22, 1.82), (2.11, 1.82), (2.11, 2.24), (1.60, 2.24), (1.60, 2.48)], C_CYAN)      # members -> campaigns
    s.add_erd_wire([(4.66, 1.905), (4.66, 2.48)], "60A5FA")                                             # groups -> devices
    s.add_erd_wire([(4.66, 1.38), (4.66, 1.24), (0.44, 1.24), (0.44, 2.85), (0.52, 2.85)], "60A5FA")    # groups -> campaigns
    s.add_erd_wire([(2.22, 2.95), (2.00, 2.95)], C_PURPLE)                                              # fw -> campaigns
    s.add_erd_wire([(3.70, 2.95), (3.92, 2.95)], C_PURPLE)                                              # fw -> devices
    s.add_erd_wire([(2.75, 3.375), (2.75, 4.18)], C_PURPLE)                                             # fw -> tasks.fromFw
    s.add_erd_wire([(3.20, 3.375), (3.20, 4.18)], C_CORAL)                                              # fw -> tasks.toFw
    s.add_erd_wire([(3.70, 3.25), (3.81, 3.25), (3.81, 4.55), (3.92, 4.55)], C_PURPLE)                  # fw -> histories
    s.add_erd_wire([(1.26, 3.56), (1.26, 4.28)], C_MINT)                                                # campaigns -> waves
    s.add_erd_wire([(2.00, 3.35), (2.11, 3.35), (2.11, 4.45), (2.22, 4.45)], C_MINT)                    # campaigns -> tasks
    s.add_erd_wire([(2.00, 4.68), (2.22, 4.68)], C_AMBER)                                               # waves -> tasks
    s.add_erd_wire([(4.66, 3.375), (4.66, 4.24)], C_CYAN)                                               # devices -> histories
    s.add_erd_wire([(5.40, 3.05), (5.48, 3.05), (5.48, 5.92), (2.96, 5.92), (2.96, 5.63)], C_CYAN)      # devices -> tasks
    s.add_erd_wire([(3.70, 5.05), (3.92, 5.05)], C_MINT)                                                # tasks -> histories (1:0..1)

    # Hàng 1 ERD (3 bảng)
    s.add_erd_pk_fk_box(0.52, 1.32, 1.48, "audit_logs", [("PK", "id"), ("FK", "actorId")], C_MUTED)
    s.add_erd_pk_fk_box(2.22, 1.38, 1.48, "members", [("PK", "id")], C_CYAN)
    s.add_erd_pk_fk_box(3.92, 1.38, 1.48, "device_groups", [("PK", "id")], "60A5FA")

    # Hàng 2 ERD (3 bảng)
    s.add_erd_pk_fk_box(0.52, 2.48, 1.48, "campaigns", [("PK", "id"), ("FK", "firmwareId"), ("FK", "targetGroupId"), ("FK", "createdBy")], C_MINT)
    s.add_erd_pk_fk_box(2.22, 2.48, 1.48, "firmware_versions", [("PK", "id"), ("FK", "uploadedBy"), ("FK", "approvedBy")], C_PURPLE)
    s.add_erd_pk_fk_box(3.92, 2.48, 1.48, "devices", [("PK", "id"), ("FK", "groupId"), ("FK", "currentFirmwareId")], C_CYAN)

    # Hàng 3 ERD (3 bảng)
    s.add_erd_pk_fk_box(0.52, 4.28, 1.48, "campaign_waves", [("PK", "id"), ("FK", "campaignId")], C_AMBER)
    s.add_erd_pk_fk_box(2.22, 4.18, 1.48, "device_tasks", [
        ("PK", "id"), ("FK", "campaignId"), ("FK", "waveId"),
        ("FK", "deviceId"), ("FK", "fromFirmwareId"), ("FK", "toFirmwareId"),
    ], C_CORAL)
    s.add_erd_pk_fk_box(3.92, 4.24, 1.48, "device_firmware_histories", [
        ("PK", "id"), ("FK", "deviceId"), ("FK", "firmwareId"), ("FK,UK", "taskId"),
    ], C_MINT)

    # Thanh chú giải ERD rút gọn dưới đáy khung trái
    s.add_rich_box(
        0.48, 6.08, 4.98, 0.96,
        [
            [("SIMPLIFIED ERD (PK / FK): ", 9.0, C_AMBER, True), ("9 Tables · 17 Foreign Keys (erd_pk_fk.*)", 9.0, C_WHITE, True)],
            [("• ", 8.5, C_CYAN, True), ("Four-Eyes CHECK: uploadedBy <> approvedBy  ·  taskId UNIQUE (1 : 0..1)", 8.5, C_ICE, False)],
            [("• ", 8.5, C_MINT, True), ("Partial UK: uq_active_device_task(deviceId) chặn trùng active task", 8.5, C_ICE, False)],
        ],
        fill_hex="0A0F33", fill_alpha=82, line_hex=C_CYAN, line_pt=0.9, geom="roundRect", adj=6000,
        pad_in=0.06, line_spc_pct=112, spc_after_pt=1.2,
    )

    # Khung Phải: 5 Thẻ kính mờ trả lời đầy đủ tất cả các ý của 5 Câu hỏi Bước 1
    s.add_glass_card(5.72, 1.15, 3.56, 1.92, "Separate Table: campaign_waves", [
        ("Cardinality 1:N:", "campaigns 1:N campaign_waves (1→10→50→100%); campaign_waves 1:N device_tasks."),
        ("SQL Query & FK:", "JOIN thống kê từng đợt; đặt UNIQUE(campaignId, waveOrder)."),
        ("Independent Lifecycle:", "Quản lý riêng status/deadlineAt; tránh JSON gây lock contention."),
    ], accent=C_CYAN, badge="Q1", title_pt=10.8, body_pt=8.4, spc_after=1.4)

    s.add_glass_card(9.40, 1.15, 3.56, 1.92, "Campaign vs. Device Task Status", [
        ("Khác Granularity:", "Lưu ở 2 bảng riêng, tuyệt đối không dùng chung 1 cột status."),
        ("campaigns.status:", "Macro-level (DRAFT, SCHEDULED, RUNNING, PAUSED, COMPLETED, ABORTED)."),
        ("device_tasks.status:", "Micro-level 8 bước; lúc RUNNING có máy SUCCESS, máy đang INSTALLING."),
    ], accent=C_PURPLE, badge="Q2", title_pt=10.8, body_pt=8.5, spc_after=1.4)

    s.add_glass_card(5.72, 3.16, 3.56, 1.98, "Derived Fields (Không lưu cứng)", [
        ("5 Metrics tính động:", "Success/Failure Rate, Completed, ActiveDownloads, TotalSuccess."),
        ("Terminal Denominator:", "Chỉ đếm task kết thúc (loại PENDING..VERIFYING, vd 950/1000=95%)."),
        ("SSoT + Redis Cache:", "Giữ device_tasks làm SSoT chống lệch số liệu; cache trên Redis."),
    ], accent=C_AMBER, badge="Q3", title_pt=10.8, body_pt=8.6, spc_after=1.4)

    s.add_glass_card(9.40, 3.16, 3.56, 1.98, "Firmware History Tracking", [
        ("Phân vai 3 bảng:", "devices.currentFirmwareId · device_firmware_histories · device_tasks."),
        ("ACID Transaction:", "Khi SUCCESS gom 1 TX: đổi task + currentFirmwareId + INSERT device_firmware_histories."),
        ("Relation 1:0..1:", "UNIQUE(taskId); lỗi/ROLLED_BACK giữ nguyên bản cũ ở Bank A."),
    ], accent=C_MINT, badge="Q4", title_pt=10.8, body_pt=8.3, spc_after=1.3)

    s.add_glass_card(5.72, 5.23, 7.24, 1.90, "Fastest-Growing Tables & Indexing / Partitioning / Archiving", [
        ("Fastest-Growing:", "device_tasks (~500k dòng/năm) & audit_logs (~2,5M dòng/năm, append-only, không ghi check-in 5')."),
        ("Indexing:", "3 Composite Index (campaignId/deviceId/waveId, status) + Partial UK uq_active_device_task chống trùng active task."),
        ("Retention Strategy:", "Range Partitioning theo thời gian (tháng/quý) + Archiving chiến dịch cũ sang Cold Storage."),
    ], accent=C_CORAL, badge="Q5", title_pt=11.0, body_pt=8.7, spc_after=1.5)
    slides.append(s)

    # =========================================================================
    # SLIDE 5: SYSTEM ARCHITECTURE & PULL MECHANISM
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(5, "System Architecture & Pull-Based Communication",
                  "Tách Control-Plane (Check-in 24 Mbps) khỏi Data-Plane (Binary Offload 20 Gbps qua S3 + CDN)",
                  "Trần Nam Hải", "60A5FA")
    # Khung sơ đồ kiến trúc Vector trực quan ở nửa trên
    s.add_shape(0.45, 1.20, 12.43, 2.95, geom="roundRect", adj=3000,
                grad_stops=[(0, "172066", 62), (100, "0D1240", 52)], line_hex=C_CYAN, line_pt=1.2)
    s.add_step_node(0.68, 1.42, 2.05, 1.05, "WEB CLIENTS", "Dev · QA · Op · Adm", "Admin Portal (HTTPS)", C_CYAN)
    s.add_arrow_right(2.80, 1.82, 0.30, 0.22, C_CYAN)
    s.add_step_node(3.18, 1.42, 2.35, 1.05, "API GATEWAY", "Admin & Campaign Svc", "JWT RBAC · Rate Limit", "60A5FA")
    s.add_arrow_right(5.60, 1.82, 0.30, 0.22, "60A5FA")
    s.add_step_node(5.98, 1.42, 2.65, 1.05, "STATE & LOCKS", "PostgreSQL + Redis", "9 Tables · Semaphore · Nonce", C_MINT)
    s.add_arrow_right(8.70, 1.82, 0.30, 0.22, C_PURPLE)
    s.add_step_node(9.08, 1.42, 3.55, 1.05, "ASYNC WORKERS", "Sweeper · Auto-Pause · AI", "Timeout Sweep & Log Analysis", C_PURPLE)

    # Hàng 2 của sơ đồ kiến trúc: Luồng thiết bị Pull & Tải trực tiếp CDN
    s.add_step_node(0.68, 2.82, 2.45, 1.12, "100.000 EDGE DEVICES", "ONT / ONU / Router", "Behind NAT · Dual-Bank A/B", C_AMBER)
    s.add_arrow_right(3.20, 3.25, 0.32, 0.22, C_AMBER)
    s.add_step_node(3.60, 2.82, 2.85, 1.12, "PULL CHECK-IN (300s)", "Device Ingestion API", "HMAC Auth · Pre-signed URL", C_CYAN)
    s.add_arrow_right(6.52, 3.25, 0.32, 0.22, C_MINT)
    s.add_step_node(6.92, 2.82, 2.85, 1.12, "DATA-PLANE OFFLOAD", "Multi-PoP ISP CDN", "Direct GET 50 MB · 20 Gbps", C_MINT)
    s.add_arrow_right(9.84, 3.25, 0.32, 0.22, C_CORAL)
    s.add_step_node(10.24, 2.82, 2.39, 1.12, "ORIGIN STORAGE", "S3 / MinIO Bucket", "Origin Pull ~2,5 GB (1000× less)", C_CORAL)

    # Nửa dưới: 2 thẻ lập luận sắc bén
    s.add_glass_card(0.45, 4.32, 6.10, 2.68, "Why PULL + Phase Offset / Jitter (vs. Push/MQTT)?", [
        ("NAT/Firewall Traversal:", "ONT đặt sau CGNAT nhà mạng với IP động, Server không thể kết nối vào."),
        ("Resource Efficiency:", "Không tốn RAM duy trì 100k persistent TCP/MQTT sockets khi trễ ≤ 5' là đủ."),
        ("Anti-Thundering Herd:", "Phase Offset hash(serialNo)%300s + Random Jitter ±30s & Exponential Backoff."),
    ], accent=C_CYAN, badge="01", body_pt=10.6)

    s.add_glass_card(6.75, 4.32, 6.13, 2.68, "Tech Stack & Binary Offload via Multi-PoP CDN", [
        ("PostgreSQL + Redis:", "ACID Transactions (Partial UK, Four-Eyes CHECK) + Semaphore/Nonce tốc độ cao."),
        ("S3 + Multi-PoP CDN:", "Backend chỉ cấp Pre-signed URL (TTL 15'), tuyệt đối không stream binary."),
        ("Control-Plane Isolation:", "Lưu lượng tải 20 Gbps tách biệt hoàn toàn, không gây nghẽn API Check-in."),
    ], accent=C_MINT, badge="02", body_pt=10.6)
    slides.append(s)

    # =========================================================================
    # SLIDE 6: FLOW 1 — RELEASE, FOUR-EYES APPROVAL & COMPATIBILITY
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(6, "Flow 1 — Release, Four-Eyes Approval & Compatibility",
                  "Sơ đồ tuần tự khái quát (Tải lên → Phê duyệt Four-Eyes → Thu hồi) & Điều kiện tương thích Q8")

    s.draw_release_sequence(0.36, 1.14, 7.42, 5.94)

    s.add_glass_card(7.92, 1.14, 5.05, 2.50, "Four-Eyes Approval (2 người độc lập)", [
        ("1. Upload (DEVELOPER):", "Tính lại SHA-256 thực tế, lưu S3 lấy fileUrl (UPLOADED)."),
        ("2. QA Review:", "Bắt buộc approvedBy ≠ uploadedBy (trùng người → 403 Forbidden)."),
        ("3. DB Constraint:", "PostgreSQL CHECK (uploadedBy <> approvedBy) khóa cứng ở CSDL."),
    ], accent=C_PURPLE, badge="01", body_pt=9.9, title_pt=12.4, spc_after=2.8)

    s.add_glass_card(7.92, 3.78, 5.05, 3.30, "Firmware Compatibility Rules (Q8)", [
        ("1. Model & Group:", "devices.model = target.model & đúng targetGroupId."),
        ("2. Min Version:", "current.versionCode ≥ minRequiredVersionCode (ngăn nhảy cóc)."),
        ("3. Integer Code (Q8):", "MAJOR*10000 + MINOR*100 + PATCH (vd v2.4.1 → 20401)."),
        ("4. Forward Only:", "current.versionCode < target.versionCode (trừ Rollback #13)."),
        ("5–6. Active & Status:", "Không có active task & status = APPROVED (check lại trước mỗi Wave)."),
    ], accent=C_MINT, badge="02", body_pt=9.8, title_pt=12.4, spc_after=2.6)
    slides.append(s)

    # =========================================================================
    # SLIDE 7: FLOW 2 — CAMPAIGN ROLLOUT SEQUENCE & WAVE DEVICE SELECTION
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(7, "Flow 2 — Campaign Rollout Sequence & Wave Selection",
                  "Sơ đồ tuần tự 4 giai đoạn (Bắt đầu → Các đợt → Báo danh → Kết quả) & Logic chọn thiết bị từng đợt")

    s.draw_campaign_sequence(0.36, 1.14, 7.72, 5.98)

    s.add_glass_card(8.22, 1.14, 4.75, 4.10, "Device Selection per Wave (Chọn máy)", [
        ("Lọc chung (Start):", "Khớp model & groupId, minRequired ≤ ver < target, APPROVED, không vướng active task."),
        ("Wave 1 · 1% (500):", "Chọn chủ đích (Lab / nội bộ ISP + đủ Hardware Revisions), loại trừ VIP · Soak 2–4h."),
        ("Wave 2 · 10% (+4.500):", "Hộ dân phổ thông 1–2 Region kiểm tải CDN, loại trừ VIP · Gate ≥95% + Soak ≥2h."),
        ("Wave 3 · 50% (+20.000):", "Mở rộng diện rộng liên vùng sau 2 kỳ Soak ổn định · Gate ≥95% + Soak."),
        ("Wave 4 · 100% (+25.000):", "Toàn bộ máy còn lại, gồm nhóm VIP cập nhật trong khung maintenanceWindow."),
    ], accent=C_MINT, badge="01", body_pt=9.8, title_pt=12.4, spc_after=3.0)

    s.add_glass_card(8.22, 5.36, 4.75, 1.76, "Concurrency & Semaphore (Q6, #9)", [
        ("Semaphore (Q6):", "sem:campaign:{id} giới hạn 500 slots; nhả slot sớm ngay khi DOWNLOADED."),
        ("2-Layer Lock (#9):", "Redis Lock(groupId) + Partial UK uq_active_device_task chặn xung đột 409."),
    ], accent=C_PURPLE, badge="02", body_pt=9.8, title_pt=12.4, spc_after=2.6)
    slides.append(s)

    # =========================================================================
    # SLIDE 8: DUAL STATE MACHINES (CAMPAIGN & DEVICE TASK LIFECYCLE)
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(8, "State Machines: Campaign & Device Task Lifecycle",
                  "Phân tách rõ vòng đời điều phối cấp Campaign (6 states) và thực thi cấp Device Task (8 states)")
    # Khung Trái: Campaign State Machine
    s.add_shape(0.45, 1.20, 6.05, 5.80, geom="roundRect", adj=3500,
                grad_stops=[(0, C_CYAN, 16), (100, "101547", 58)], line_hex=C_CYAN, line_pt=1.3)
    s.add_rich_box(0.65, 1.28, 5.65, 0.44, [[("1. CAMPAIGN LIFECYCLE (6 STATES)", 12.2, C_CYAN, True)]], spc_after_pt=0)
    s.add_step_node(0.70, 1.82, 1.65, 0.88, "INITIAL", "DRAFT", "Operator tạo mới", C_ICE)
    s.add_arrow_right(2.40, 2.15, 0.24, 0.18, C_ICE)
    s.add_step_node(2.70, 1.82, 1.65, 0.88, "SCHEDULE", "SCHEDULED", "Scheduler kích hoạt", "60A5FA")
    s.add_arrow_right(4.40, 2.15, 0.24, 0.18, C_MINT)
    s.add_step_node(4.70, 1.82, 1.55, 0.88, "ACTIVE", "RUNNING", "Thực thi Wave 1→4", C_MINT)

    s.add_step_node(0.70, 3.02, 1.80, 0.92, "SUSPENDED", "PAUSED", "Auto-Pause / Op Pause", C_AMBER)
    s.add_step_node(2.72, 3.02, 1.70, 0.92, "TERMINAL", "COMPLETED", "Wave 4 xong / Deadline", C_CYAN)
    s.add_step_node(4.62, 3.02, 1.63, 0.92, "TERMINAL", "ABORTED", "PENDING → FAILED", C_CORAL)

    s.add_rich_box(0.68, 4.12, 5.60, 2.75, [
        [("▸ ", 10.8, C_CYAN, True), ("Wave Status Rule: ", 10.8, C_WHITE, True), ("Wave không có trạng thái FAILED; khi vượt ngưỡng lỗi, Campaign chuyển sang PAUSED.", 10.8, C_TEXT, False)],
        [("▸ ", 10.8, C_AMBER, True), ("In-Flight Safety: ", 10.8, C_WHITE, True), ("Khi PAUSED/ABORTED, máy đang flash chạy nốt an toàn; task PENDING chưa chạy đổi sang FAILED (CAMPAIGN_ABORTED) để giải phóng khóa UK.", 10.8, C_TEXT, False)],
        [("▸ ", 10.8, C_MINT, True), ("Wave Deadline (Q7): ", 10.8, C_WHITE, True), ("Mỗi Wave có deadlineAt (mặc định +24h) chống kẹt chiến dịch do máy OFFLINE.", 10.8, C_TEXT, False)],
    ], line_spc_pct=116, spc_after_pt=4.5)

    # Khung Phải: Device Task State Machine
    s.add_shape(6.72, 1.20, 6.16, 5.80, geom="roundRect", adj=3500,
                grad_stops=[(0, C_PURPLE, 16), (100, "101547", 58)], line_hex=C_PURPLE, line_pt=1.3)
    s.add_rich_box(6.92, 1.28, 5.75, 0.44, [[("2. DEVICE TASK LIFECYCLE (8 STATES)", 12.2, C_LAVENDER, True)]], spc_after_pt=0)
    d_steps = [
        ("1. QUEUED", "PENDING", "Chờ Check-in", C_ICE),
        ("2. GET 15'", "DOWNLOADING", "Giữ 1 Slot tải", C_CYAN),
        ("3. FLASH 10'", "INSTALLING", "Nhả Slot · Bank B", "60A5FA"),
        ("4. BOOT 5'", "VERIFYING", "Watchdog Timer", C_PURPLE),
    ]
    for idx, (dt, dn, ds, dc) in enumerate(d_steps):
        dx = 6.90 + idx * 1.46
        s.add_step_node(dx, 1.82, 1.36, 0.88, dt, dn, ds, dc)

    s.add_step_node(6.90, 3.02, 1.36, 0.92, "TERMINAL", "SUCCESS", "Update currentFw", C_MINT)
    s.add_step_node(8.36, 3.02, 1.42, 0.92, "WATCHDOG", "ROLLED_BACK", "Về Bank A · No retry", C_CORAL)
    s.add_step_node(9.88, 3.02, 1.36, 0.92, "RETRYABLE", "FAILED", "Retry ≤3 lần", C_AMBER)
    s.add_step_node(11.34, 3.02, 1.36, 0.92, "NO HEARTBEAT", "TIMEOUT", "Quá 15/10/5'", C_AMBER)

    s.add_rich_box(6.92, 4.12, 5.78, 2.75, [
        [("▸ ", 10.8, C_LAVENDER, True), ("Retry & Exponential Backoff (Q9): ", 10.8, C_WHITE, True), ("Tối đa 3 lần (1' → 5' → 15'); ROLLED_BACK không tự động retry.", 10.8, C_TEXT, False)],
        [("▸ ", 10.8, C_MINT, True), ("Active Partition Safety (#5): ", 10.8, C_WHITE, True), ("Giữ nguyên firmware cũ ở Bank A cho tới khi VERIFYING báo SUCCESS.", 10.8, C_TEXT, False)],
        [("▸ ", 10.8, C_CYAN, True), ("Idempotency & Reconciliation (#8): ", 10.8, C_WHITE, True), ("Khóa (taskId, attempt, stage) xử lý trùng request; tự đối soát qua currentVersion ở kỳ check-in kế tiếp.", 10.8, C_TEXT, False)],
    ], line_spc_pct=116, spc_after_pt=4.5)
    slides.append(s)

    # =========================================================================
    # SLIDE 9: ERROR HANDLING, DUAL-BANK A/B & AUTO-PAUSE
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(9, "Error Handling, Dual-Bank A/B & Auto-Pause",
                  "Ma trận xử lý 6 kịch bản sự cố từ tầng phần cứng thiết bị đến điều phối chiến dịch",
                  "Nam Hải · Đức Văn · Trọng Hiếu", C_CORAL)
    s.add_glass_table(
        0.45, 1.22,
        col_widths=[2.15, 2.55, 3.25],
        row_h=0.82,
        headers=["Failure Scenario", "Cơ chế phát hiện", "Cơ chế khôi phục / Điều phối"],
        rows=[
            [("1. Network Drop (Tải)", C_CYAN, True), ("Socket error / HTTP timeout", C_TEXT, False),
             ("Nhả ngay slot tải; về PENDING retry 1'→5'→15'", C_WHITE, False)],
            [("2. Power Loss / Silent", C_AMBER, True), ("Sweeper quá 15' / 10' / 5'", C_TEXT, False),
             ("Đánh dấu TIMEOUT + retry; bật lại vẫn boot Bank A", C_WHITE, False)],
            [("3. Checksum Mismatch", C_AMBER, True), ("SHA-256(file) ≠ checksum", C_TEXT, False),
             ("Hủy file lỗi trước khi flash; retry tối đa 3 lần", C_WHITE, False)],
            [("4. Post-Flash Boot-loop", C_CORAL, True), ("Watchdog đếm boot_try == 3", C_TEXT, False),
             ("Bootloader tự về Bank A, báo ROLLED_BACK (no retry)", C_MINT, True)],
            [("5. Concurrency / Spike", C_PURPLE, True), ("Lock+Partial UK / Worker 30s", C_TEXT, False),
             ("Từ chối 409; Auto-Pause chuyển PAUSED trong ≤ 30s", C_WHITE, False)],
            [("6. Post-Completed Fault\n(Bonus #13)", C_LAVENDER, True), ("NOC Monitoring / Hậu kiểm", C_TEXT, False),
             ("ADMIN /deprecate + tạo Rollback Campaign từ histories", C_MINT, True)],
        ],
        header_accent=C_CORAL,
        font_pt=9.6,
    )
    s.add_glass_card(8.62, 1.22, 4.26, 2.72, "Dual-Bank A/B & Watchdog", [
        ("Bank A (Active):", "Giữ nguyên firmware cũ ổn định; mất điện lúc flash không gây brick."),
        ("Bank B (Inactive):", "Ghi bản mới, đặt boot_try=1; lỗi boot 3 lần tự fallback về Bank A."),
    ], accent=C_MINT, badge="HW", body_pt=10.5)

    s.add_glass_card(8.62, 4.10, 4.26, 2.86, "Auto-Pause & Observability (#11)", [
        ("FailureRate (Q3, Q4):", "Lỗi_cuối / Task_kết_thúc trong Wave đang chạy (không đếm retry)."),
        ("Cold-Start Guard:", "Đợi mẫu N ≥ min(50, 50% Wave) tránh dừng sớm do nhiễu nhỏ."),
        ("Observability Alerts:", "Cảnh báo khi ROLLED_BACK > 0 tăng nhanh hoặc dồn TIMEOUT ở VERIFYING."),
    ], accent=C_CYAN, badge="SW", body_pt=10.5)
    slides.append(s)

    # =========================================================================
    # SLIDE 10: CAPACITY ESTIMATION, BOTTLENECKS & 10X SCALING
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(10, "Capacity Estimation, Bottlenecks & 10× Scaling",
                  "Toàn bộ số liệu được kiểm chứng bằng capacity_calc.py (16/16 asserts PASS) dựa trên đề bài",
                  "Nguyễn Trọng Hiếu", C_PURPLE)
    kpis = [
        ("333 RPS", "Avg Check-in (100k / 300s)", "Peak Herd: 1.500–3.000 RPS → Còn ~433 RPS nhờ Phase Offset", C_CYAN),
        ("250 GB", "10% Cumulative Wave (5.000 máy)", "Riêng Wave 2 (+9%): 225 GB · Toàn chiến dịch 50k máy: 2,5 TB", "60A5FA"),
        ("20 Gbps", "Peak Egress (500 slots × 5 MB/s)", "Không giới hạn slot = 2 Tbps · Multi-PoP CDN giảm tải 1.000×", C_CORAL),
        ("~49 PHÚT", "Download + Install 4 Waves (Q6)", "Tổng: ~4,8h (ONLINE) · 8h (deadline 1h) · 100h (mặc định Q7 24h)", C_MINT),
        ("500K / NĂM", "Tăng trưởng Bảng device_tasks", "Kèm ~2,5M dòng audit_logs (~1,4 GB/năm · Không log heartbeat)", C_AMBER),
        ("1.000.000", "10× Scale Scenario (1M Devices)", "3.333 RPS avg · 30.000 RPS peak · 200 Gbps nếu mở 5.000 slots", C_PURPLE),
    ]
    for idx, (k_num, k_lbl, k_sub, k_col) in enumerate(kpis):
        kx = 0.48 + (idx % 3) * 4.18
        ky = 1.22 + (idx // 3) * 1.72
        s.add_kpi_card(kx, ky, 3.98, 1.56, k_num, k_lbl, k_sub, accent=k_col)

    s.add_glass_card(0.48, 4.75, 12.37, 2.22, "Bottleneck Analysis & 10× Scaling Strategy (1.000.000 Devices)", [
        ("1. Primary Bottleneck — Egress 20 → 200 Gbps:", "Triển khai Multi-PoP ISP CDN + phân bổ Download Semaphore theo từng khu vực PoP."),
        ("2. Check-in Spike 30.000 RPS & DB Write Load:", "Stateless Ingestion bật HTTP/2 + TLS Resumption; đệm lastCheckInAt trên Redis, batch flush DB mỗi 30–60s."),
        ("3. Table Growth (5M tasks + 25M audits/năm):", "Redis Cluster (shard theo campaignId) + PostgreSQL Range Partitioning theo tháng & Cold Storage S3."),
    ], accent=C_CYAN, body_pt=10.5, spc_after=3.0)
    slides.append(s)

    # =========================================================================
    # SLIDE 11: SECURITY — RBAC MATRIX, DEVICE AUTH & AUDIT TRAIL
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(11, "Security: RBAC Matrix, Device Auth & Audit Trail",
                  "Segregation of Duties · Four-Eyes Approval · Per-Device HMAC · Append-Only Audit Trail",
                  "Nguyễn Trọng Hiếu", C_PURPLE)
    s.add_glass_table(
        0.45, 1.22,
        col_widths=[2.75, 0.90, 0.90, 0.90, 1.00, 0.95],
        row_h=0.71,
        headers=["API Endpoint (Bước 3)", "ADMIN", "DEV", "QA", "OPER.", "DEVICE"],
        rows=[
            [("POST /api/firmware (Upload)", C_WHITE, True), ("✘", C_MUTED, False), ("✔", C_MINT, True),
             ("✘", C_MUTED, False), ("✘", C_MUTED, False), ("✘", C_MUTED, False)],
            [("PATCH /firmware/{id}/approve*", C_WHITE, True), ("✘", C_MUTED, False), ("✘", C_MUTED, False),
             ("✔ Four-Eyes", C_MINT, True), ("✘", C_MUTED, False), ("✘", C_MUTED, False)],
            [("PATCH /firmware/{id}/deprecate", C_WHITE, True), ("✔", C_MINT, True), ("✘", C_MUTED, False),
             ("✘", C_MUTED, False), ("✘", C_MUTED, False), ("✘", C_MUTED, False)],
            [("POST · PATCH /api/campaigns/*", C_WHITE, True), ("✘*", C_AMBER, False), ("✘", C_MUTED, False),
             ("✘", C_MUTED, False), ("✔", C_MINT, True), ("✘", C_MUTED, False)],
            [("GET /firmware · /devices · /tasks", C_WHITE, True), ("✔", C_MINT, True), ("✔*", C_ICE, False),
             ("✔", C_MINT, True), ("✔", C_MINT, True), ("✘", C_MUTED, False)],
            [("GET /api/audit-logs", C_WHITE, True), ("✔", C_MINT, True), ("✘", C_MUTED, False),
             ("✘", C_MUTED, False), ("✘", C_MUTED, False), ("✘", C_MUTED, False)],
            [("POST /device-agent/check-in & result", C_WHITE, True), ("✘ 401", C_CORAL, False), ("✘ 401", C_CORAL, False),
             ("✘ 401", C_CORAL, False), ("✘ 401", C_CORAL, False), ("✔ HMAC", C_CYAN, True)],
        ],
        header_accent=C_PURPLE,
        font_pt=9.7,
    )
    s.add_glass_card(8.05, 1.22, 4.82, 2.82, "Per-Device HMAC-SHA256 vs. Web JWT", [
        ("Canonical Payload:", "serialNo + timestamp + nonce + METHOD + PATH + SHA256(body)."),
        ("Anti-Replay:", "Lệch timestamp > 300s hoặc trùng Redis Nonce → từ chối 401."),
        ("Secret Isolation:", "Lưu secret riêng từng máy tại KMS → lộ 1 máy chỉ rotate 1 máy."),
    ], accent=C_CYAN, badge="AUTH", body_pt=10.5)

    s.add_glass_card(8.05, 4.20, 4.82, 2.80, "Append-Only Audit Trail (audit_logs)", [
        ("Actor Types:", "MEMBER (FK) · SYSTEM (Auto-pause) · DEVICE (actorId = NULL)."),
        ("Immutability:", "Không API sửa/xóa + REVOKE UPDATE/DELETE + Trigger (mở rộng: Hash-chain/WORM)."),
        ("Security Logging:", "Ghi cả các truy cập bị từ chối 401/403; không ghi check-in 5'."),
    ], accent=C_MINT, badge="LOG", body_pt=10.3)
    slides.append(s)

    # =========================================================================
    # SLIDE 12: REST API OUTLINE & CORE ENDPOINTS (*)
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(12, "REST API Design & 3 Core Endpoints (*)",
                  "Chuẩn Response Envelope { status, message, data } · Semantic HTTP Codes & Dual Auth Domains",
                  "Trần Nam Hải", "60A5FA")
    s.add_glass_card(0.45, 1.22, 5.25, 5.76, "RESTful Design Principles (Bước 3)", [
        ("Resource Nouns:", "Dùng danh từ tài nguyên: /api/firmware, /devices, /campaigns, /audit-logs."),
        ("HTTP Methods:", "GET (truy vấn) · POST (khởi tạo / check-in) · PATCH (chuyển trạng thái)."),
        ("Semantic Status Codes:", "200/201 · 400 (Invalid Input) · 401 (Auth/Replay) · 403 (RBAC / Four-Eyes / Ownership) · 404 · 409 (State Conflict / Duplicate Active Task)."),
        ("Binary Reference:", "File .bin lưu trên S3/CDN; Database chỉ lưu fileUrl & SHA-256 checksum."),
        ("Dual Auth Domains:", "Thiết bị chạy tự động không có user session → tách riêng /api/device-agent/* xác thực bằng Per-Device HMAC thay vì JWT."),
    ], accent=C_CYAN, badge="REST", body_pt=10.4, spc_after=5.0)

    s.add_glass_card(5.88, 1.22, 7.00, 1.80, "1. POST /api/campaigns (*)  —  Create Campaign (JWT OPERATOR)", [
        ("Request:", "{ name, firmwareId, targetGroupId, failureThresholdPercent: 5.0, maxConcurrentDevices: 500, waves: [1,10,50,100] }"),
        ("Response:", "201 Created { campaignId, status: DRAFT|SCHEDULED }  |  403 Forbidden  |  409 FIRMWARE_NOT_APPROVED"),
    ], accent="60A5FA", body_pt=10.1, title_pt=11.8, spc_after=2.5)

    s.add_glass_card(5.88, 3.20, 7.00, 1.80, "2. POST /api/device-agent/check-in (*)  —  Device Pull Check-in (HMAC)", [
        ("Request:", "{ serialNo, model, currentVersion, activePartition }  +  Headers X-Device-Serial / Timestamp / Nonce / Signature"),
        ("Response:", "200 OK { action: UPDATE, downloadUrl (TTL 15'), checksum } hoặc { action: NO_TASK }  |  401 Replay  |  403"),
    ], accent=C_MINT, body_pt=10.1, title_pt=11.8, spc_after=2.5)

    s.add_glass_card(5.88, 5.18, 7.00, 1.80, "3. POST /api/device-agent/tasks/{id}/result (*) — Report Task Result (HMAC)", [
        ("Request:", "{ attempt, stage: DOWNLOADED | INSTALLING | VERIFYING | SUCCESS | FAILED | ROLLED_BACK, errorCode }"),
        ("Response:", "200 OK { status, duplicate: true|false }  |  403 TASK_NOT_OWNED  |  404  |  409 INVALID_TRANSITION"),
    ], accent=C_AMBER, body_pt=10.1, title_pt=11.8, spc_after=2.5)
    slides.append(s)

    # =========================================================================
    # SLIDE 13: AI / LLM ERROR LOG CLASSIFIER & PROMPT ITERATION LOG
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(13, "AI / LLM Application: Error Log Classifier & Prompt Log",
                  "Option C: PII Anonymization + Strict JSON Schema + 2-Layer Validator + Human-in-the-Loop",
                  "Nguyễn Trọng Hiếu", C_PURPLE)
    ai_pipe = [
        ("1. SQL AGGREGATOR", "≤ 20 errorGroups[]", "Mask serial → SN-####\nGiảm 99,8% token, xóa PII", C_CYAN),
        ("2. STRUCTURED PROMPT", "8 Root-Cause Labels", "Chạy async khi PAUSED /\nWave COMPLETED (N≥50)", "60A5FA"),
        ("3. STRICT SCHEMA", "6 Advisory Actions", "additionalProperties: false\nKhông có lệnh abort/pause", C_PURPLE),
        ("4. OUTPUT VALIDATOR", "2-Layer Verification", "Kiểm tra Schema + Đối chiếu\nmã lỗi & SN thuộc Input", C_AMBER),
        ("5. HUMAN-IN-THE-LOOP", "Operator Confirmation", "AI timeout/lỗi → Ẩn Panel\nAuto-Pause vẫn chạy độc lập", C_MINT),
    ]
    for idx, (pt, pn, pd, pc) in enumerate(ai_pipe):
        px = 0.45 + idx * 2.52
        s.add_step_node(px, 1.22, 2.30, 1.42, pt, pn, pd, pc)
        if idx < 4:
            s.add_arrow_right(px + 2.33, 1.82, 0.16, 0.18, pc)

    if bot_img.exists():
        s.add_framed_image(bot_img, 0.45, 2.85, 3.45, 4.12, white_mat=False, accent=C_PURPLE,
                           caption="Read-Only AI Diagnostic Assistant")

    s.add_kpi_card(
        4.08, 2.85, 2.75, 1.95,
        "5 / 5 PASS",
        "Prompt v2 Validation Rate",
        "Tăng từ 3/5 (60%) ở v1 trên bộ 5 mẫu kiểm thử thực tế",
        accent=C_MINT,
    )
    s.add_kpi_card(
        4.08, 5.02, 2.75, 1.95,
        "2,09% < 5%",
        "Early Kernel Panic Detection",
        "Chưa chạm ngưỡng Auto-Pause 5% nhưng AI gắn cờ HIGH kịp thời",
        accent=C_CORAL,
    )

    s.add_glass_card(7.02, 2.85, 5.85, 4.12, "3 Real LLM Failure Cases Fixed (docs/prompt-log.md)", [
        ("1. Prompt Injection Echo (Sample 05):", "Ở v1, LLM trích dẫn nguyên văn chuỗi 'ignore previous instructions...' vào evidence gây cảnh báo SEM_INJECTION_ECHO → Sửa ở v2: tham chiếu gián tiếp theo tên trường + gắn cờ SUSPICIOUS_INSTRUCTION_TEXT."),
        ("2. MaxLength Overflow (Sample 01 & 05):", "LLM sinh chuỗi 282–293 ký tự vượt trần Schema (200 ký tự) → Khóa rõ giới hạn ≤ 160 ký tự/dòng ngay trong Prompt v2."),
        ("3. Domain Rule Mismatch Q7 (Sample 04):", "LLM gợi ý retry_later cho WAVE_DEADLINE_EXCEEDED (không tự retry theo Q7) → Bổ sung quy ước Q7 vào Context, LLM đổi sang investigate."),
    ], accent=C_AMBER, badge="FIX", body_pt=10.1, spc_after=3.8)
    slides.append(s)

    # =========================================================================
    # SLIDE 14: DESIGN TRADE-OFFS & MVP ROADMAP
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(14, "Design Trade-offs & MVP Roadmap",
                  "Phân tích đánh đổi kỹ thuật trên 4 quyết định kiến trúc cốt lõi và lộ trình phát triển",
                  "Nguyễn Trọng Hiếu", C_PURPLE)
    s.add_glass_table(
        0.45, 1.22,
        col_widths=[2.35, 2.15, 3.25],
        row_h=1.12,
        headers=["Selected Approach (✔)", "Rejected Alternative (✘)", "Engineering Trade-off & Rationale"],
        rows=[
            [("PULL 5' + Phase Offset", C_MINT, True), ("Server Push / Persistent MQTT", C_CORAL, False),
             ("Chấp nhận độ trễ ≤ 5' để đi xuyên NAT/CGNAT 100% & tối ưu RAM", C_TEXT, False)],
            [("Direct S3 + Multi-PoP CDN", C_MINT, True), ("Stream Binary qua API Server", C_CORAL, False),
             ("Tránh 20 Gbps gây nghẽn Control-Plane; đổi lại quản lý Pre-signed URL", C_TEXT, False)],
            [("campaign_waves + Partial UK", C_MINT, True), ("JSON Array + App-only Lock", C_CORAL, False),
             ("Hỗ trợ SQL JOIN từng đợt & đảm bảo ACID chống trùng active task", C_TEXT, False)],
            [("Dual-Bank + Per-Device HMAC", C_MINT, True), ("Single-Bank + Shared Token", C_CORAL, False),
             ("Tốn gấp đôi dung lượng Flash nhưng Zero-Brick & cô lập lộ secret", C_TEXT, False)],
        ],
        header_accent=C_CYAN,
        font_pt=9.7,
    )
    s.add_glass_card(8.42, 1.22, 4.45, 2.65, "Phase 1: Core MVP Scope", [
        ("Core Platform:", "ERD 9 bảng, Four-Eyes Approval, Integer versionCode, Pull HMAC."),
        ("Rollout Safety:", "Canary 4 Waves, Auto-Pause, 500 Slots, Maintenance Window & Rollback."),
        ("Verification:", "Append-Only Audit (REVOKE + Trigger), AI Validator & FastAPI Prototype."),
    ], accent=C_MINT, badge="MVP", body_pt=10.2, spc_after=2.8)

    s.add_arrow_down(10.50, 3.92, 0.30, 0.26, C_PURPLE)

    s.add_glass_card(8.42, 4.25, 4.45, 2.60, "Phase 2: Post-MVP (1M+ Devices)", [
        ("Bandwidth Opt:", "Delta Binary Patching (giảm 50 MB → 3–5 MB) & Local Partition Switch."),
        ("Hardware Auth:", "mTLS với chứng chỉ X.509 lưu trong chip phần cứng TPM / Secure Element."),
        ("Enterprise Ops:", "Regional Semaphore theo ISP PoP, Kafka Ingestion & Hash-chain + WORM."),
    ], accent=C_PURPLE, badge="V2", body_pt=10.2, spc_after=2.8)
    slides.append(s)

    # =========================================================================
    # SLIDE 15: TEAM CONTRIBUTIONS & KEY TAKEAWAYS
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(15, "Individual Contributions & Key Takeaways",
                  "Phân công chuyên sâu, Cross-review đồng bộ quy ước Q1–Q10 và minh bạch lịch sử Git",
                  "Nguyễn Trọng Hiếu", C_PURPLE)
    contribs = [
        ("A", "Nguyễn Trí Dũng · Domain & Data Architect", [
            ("ERD & Step 1 Rationale:", "Thiết kế erd.dbml / erd_pk_fk.* 9 bảng, Four-Eyes CHECK & Indexing."),
            ("Release & Compatibility:", "Sequence Release/Approve & ma trận versionCode số nguyên (Slide 3, 4, 6)."),
        ], C_CYAN),
        ("B", "Trần Nam Hải · Device & Edge Protocol", [
            ("Edge Protocol & Safety:", "Pull + Jitter, Dual-Bank Watchdog, Task State Machine & Idempotency."),
            ("REST API & Prototype:", "Đặc tả 14 API (Slide 5, 8R, 9, 12) + FastAPI Prototype & 50-ONT Simulator."),
        ], "60A5FA"),
        ("C", "Trần Đức Văn · Campaign & Concurrency", [
            ("Canary & Auto-Pause:", "Rollout 1→100% (exclude VIP), Auto-Pause N≥50 & Campaign State Machine."),
            ("Concurrency & Ops:", "Redis Lock + Partial UK, Semaphore, Observability & Timezone (Slide 7, 8L, 9)."),
        ], C_MINT),
        ("D", "Nguyễn Trọng Hiếu · Scale, Security & AI Lead", [
            ("Capacity & Security:", "Mô hình 20 Gbps / 10× (capacity_calc.py), RBAC, HMAC, Audit & Rollback #13."),
            ("Advisory AI & Deck:", "2-Layer Validator, thực nghiệm LLM (prompt-log.md), Mock Demo & 16 Slides."),
        ], C_PURPLE),
    ]
    for idx, (badge, ct, c_items, c_col) in enumerate(contribs):
        cx = 0.45 + (idx % 2) * 6.28
        cy = 1.22 + (idx // 2) * 2.15
        s.add_glass_card(cx, cy, 6.12, 1.98, ct, c_items, accent=c_col, badge=badge, body_pt=10.2, spc_after=3.5)

    s.add_glass_card(0.45, 5.55, 12.40, 1.42, "Key Engineering Takeaways", [
        ("Schema & Contract-First (Q1–Q10)", "giúp 4 phân hệ tích hợp không lệch trạng thái  ·  ")
        , ("Defense-in-Depth (Hardware Watchdog → DB Constraints → Canary Auto-Pause)", "kèm kiểm chứng bằng scripts thực tế thay vì tin mù quáng vào AI."),
    ], accent=C_AMBER, body_pt=10.4, spc_after=2.0)
    slides.append(s)

    # =========================================================================
    # SLIDE 16: VERIFICATION DEMOS & Q&A
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(16, "Verification Demos & Q&A",
                  "Thiết kế đi kèm Prototype thực thi, kịch bản kiểm chứng định lượng và đạt 38/38 tiêu chí rà soát",
                  "Nhóm 5", C_CYAN)
    s.add_glass_card(0.48, 1.25, 7.65, 2.45, "3 Verification Suites trong GitHub Repository", [
        ("1. FastAPI Prototype & Simulator ×60 (prototype/):", "Mô phỏng 50 ONT Pull check-in HMAC, lỗi đứt mạng retry & Watchdog tự ROLLED_BACK."),
        ("2. RBAC, Four-Eyes & Audit Demo (mock_platform_demo.py):", "9/9 self-tests PASS — chặn vi phạm Four-Eyes (403), chặn Replay Nonce (401) & kiểm chứng append-only."),
        ("3. Capacity & AI Validators (capacity_calc.py + validate_output.py):", "16/16 asserts quy mô & 5/5 LLM v2 outputs vượt qua Schema/Semantic Validator."),
    ], accent=C_MINT, badge="DEMO", body_pt=10.3, spc_after=3.2)

    s.add_glass_card(0.48, 3.85, 7.65, 1.85, "Q&A Topic Ownership (3–5 phút Hỏi đáp)", [
        ("Nguyễn Trí Dũng:", "ERD, History, Compatibility  ·  Trần Nam Hải: Pull/Jitter, Dual-Bank, Idempotency, REST API."),
        ("Trần Đức Văn:", "Canary VIP, Auto-Pause, Concurrency  ·  Nguyễn Trọng Hiếu: 20 Gbps, 10× Scale, RBAC/HMAC, AI & Rollback."),
    ], accent=C_CYAN, badge="Q&A", body_pt=10.2, spc_after=3.5)

    s.add_shape(
        0.48, 5.86, 7.65, 1.12, geom="roundRect", adj=8000,
        grad_stops=[(0, "1D4ED8", 85), (100, "6D28D9", 85)], grad_angle_deg=0,
        line_hex=C_CYAN, line_pt=1.5, glow_hex=C_CYAN,
    )
    s.add_rich_box(
        0.60, 5.92, 7.40, 1.00,
        [
            [("XIN CẢM ƠN DASAN VIETNAM & HỘI ĐỒNG TUYỂN DỤNG!", 17.5, C_WHITE, True, "Segoe UI Black")],
            [("Nhóm 5 sẵn sàng lắng nghe và giải đáp mọi câu hỏi phản biện.", 11.5, C_ICE, False)],
        ],
        align="ctr", valign="ctr", spc_after_pt=1.5,
    )

    if bot_img.exists():
        s.add_framed_image(bot_img, 8.35, 1.25, 4.50, 5.73, white_mat=False, accent=C_CYAN,
                           caption="38 / 38 Gate Criteria Converged · Ready for Q&A")

    slides.append(s)
    assert len(slides) == 16
    return slides


# ==================== ĐÓNG GÓI GÓI TIN OPENXML (.PPTX) ====================

THEME_XML = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="DASAN Cosmic Tech">
  <a:themeElements>
    <a:clrScheme name="DASAN Cosmic">
      <a:dk1><a:srgbClr val="060824"/></a:dk1>
      <a:lt1><a:srgbClr val="FFFFFF"/></a:lt1>
      <a:dk2><a:srgbClr val="111856"/></a:dk2>
      <a:lt2><a:srgbClr val="F1F5F9"/></a:lt2>
      <a:accent1><a:srgbClr val="38BDF8"/></a:accent1>
      <a:accent2><a:srgbClr val="34D399"/></a:accent2>
      <a:accent3><a:srgbClr val="A855F7"/></a:accent3>
      <a:accent4><a:srgbClr val="FBBF24"/></a:accent4>
      <a:accent5><a:srgbClr val="FB7185"/></a:accent5>
      <a:accent6><a:srgbClr val="60A5FA"/></a:accent6>
      <a:hlink><a:srgbClr val="38BDF8"/></a:hlink>
      <a:folHlink><a:srgbClr val="C4B5FD"/></a:folHlink>
    </a:clrScheme>
    <a:fontScheme name="DASAN Cosmic Fonts">
      <a:majorFont><a:latin typeface="Segoe UI Black"/><a:ea typeface="Segoe UI"/><a:cs typeface="Segoe UI"/></a:majorFont>
      <a:minorFont><a:latin typeface="Segoe UI"/><a:ea typeface="Segoe UI"/><a:cs typeface="Segoe UI"/></a:minorFont>
    </a:fontScheme>
    <a:fmtScheme name="DASAN Effects">
      <a:fillStyleLst>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
      </a:fillStyleLst>
      <a:lnStyleLst>
        <a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>
        <a:ln w="19050"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>
        <a:ln w="25400"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>
      </a:lnStyleLst>
      <a:effectStyleLst>
        <a:effectStyle><a:effectLst/></a:effectStyle>
        <a:effectStyle><a:effectLst/></a:effectStyle>
        <a:effectStyle><a:effectLst/></a:effectStyle>
      </a:effectStyleLst>
      <a:bgFillStyleLst>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
      </a:bgFillStyleLst>
    </a:fmtScheme>
  </a:themeElements>
</a:theme>"""

SLIDE_MASTER_XML = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
             xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:bg><p:bgRef idx="1001"><a:schemeClr val="dk1"/></p:bgRef></p:bg>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
    </p:spTree>
  </p:cSld>
  <p:clrMap bg1="dk1" tx1="lt1" bg2="dk2" tx2="lt2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
  <p:sldLayoutIdLst>
    <p:sldLayoutId id="2147483649" r:id="rId1"/>
  </p:sldLayoutIdLst>
  <p:txStyles>
    <p:titleStyle><a:lvl1pPr algn="l"><a:defRPr sz="2800" b="1"/></a:lvl1pPr></p:titleStyle>
    <p:bodyStyle><a:lvl1pPr algn="l"><a:defRPr sz="1400"/></a:lvl1pPr></p:bodyStyle>
    <p:otherStyle><a:lvl1pPr algn="l"><a:defRPr sz="1200"/></a:lvl1pPr></p:otherStyle>
  </p:txStyles>
</p:sldMaster>"""

SLIDE_LAYOUT_XML = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
             xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"
             type="blank" preserve="1">
  <p:cSld name="Blank">
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sldLayout>"""


def write_pptx(slides: list[CosmicSlide], out_path: Path) -> None:
    media_map: dict[Path, str] = {}
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for sl in slides:
            for _, img_path in sl.images:
                if img_path not in media_map:
                    ext = img_path.suffix.lower()
                    m_name = f"image{len(media_map) + 1}{ext}"
                    media_map[img_path] = m_name
                    zf.writestr(f"ppt/media/{m_name}", img_path.read_bytes())

        slide_overrides = "\n".join(
            f'  <Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
            for i in range(1, len(slides) + 1)
        )
        zf.writestr("[Content_Types].xml", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Default Extension="jpg" ContentType="image/jpeg"/>
  <Default Extension="jpeg" ContentType="image/jpeg"/>
  <Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>
  <Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>
  <Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>
  <Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>
  <Override PartName="/ppt/presProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presProps+xml"/>
  <Override PartName="/ppt/viewProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.viewProps+xml"/>
  <Override PartName="/ppt/tableStyles.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.tableStyles+xml"/>
  <Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
  <Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
{slide_overrides}
</Types>""")

        zf.writestr("_rels/.rels", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>""")

        zf.writestr("docProps/core.xml", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
                   xmlns:dc="http://purl.org/dc/elements/1.1/"
                   xmlns:dcterms="http://purl.org/dc/terms/"
                   xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>DASAN Vietnam - Thiết kế Hệ thống Nền tảng Triển khai Cập nhật Firmware (Nhóm 5)</dc:title>
  <dc:creator>Nhóm 5: Nguyễn Trí Dũng, Trần Nam Hải, Trần Đức Văn, Nguyễn Trọng Hiếu</dc:creator>
  <dcterms:created xsi:type="dcterms:W3CDTF">2026-11-25T08:15:00Z</dcterms:created>
</cp:coreProperties>""")

        zf.writestr("docProps/app.xml", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">
  <Application>DASAN Cosmic Presentation Designer</Application>
  <Slides>{len(slides)}</Slides>
  <PresentationFormat>Widescreen</PresentationFormat>
</Properties>""")

        sld_rels = "\n".join(
            f'  <Relationship Id="rId{5 + i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>'
            for i in range(1, len(slides) + 1)
        )
        zf.writestr("ppt/_rels/presentation.xml.rels", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/presProps" Target="presProps.xml"/>
  <Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/viewProps" Target="viewProps.xml"/>
  <Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/tableStyles" Target="tableStyles.xml"/>
{sld_rels}
</Relationships>""")

        sld_ids = "\n".join(
            f'    <p:sldId id="{255 + i}" r:id="rId{5 + i}"/>'
            for i in range(1, len(slides) + 1)
        )
        zf.writestr("ppt/presentation.xml", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
                xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
                xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"
                saveSubsetFonts="1">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>
  <p:sldIdLst>
{sld_ids}
  </p:sldIdLst>
  <p:sldSz cx="{SLIDE_W}" cy="{SLIDE_H}"/>
  <p:notesSz cx="6858000" cy="9144000"/>
  <p:defaultTextStyle>
    <a:defPPr><a:defRPr lang="vi-VN"/></a:defPPr>
  </p:defaultTextStyle>
</p:presentation>""")

        zf.writestr("ppt/presProps.xml", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentationPr xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
                  xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
                  xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"/>""")
        zf.writestr("ppt/viewProps.xml", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:viewPr xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
          xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
          xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"/>""")
        zf.writestr("ppt/tableStyles.xml", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:tblStyleLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" def="{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}"/>""")

        zf.writestr("ppt/theme/theme1.xml", THEME_XML)
        zf.writestr("ppt/slideMasters/slideMaster1.xml", SLIDE_MASTER_XML)
        zf.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>""")
        zf.writestr("ppt/slideLayouts/slideLayout1.xml", SLIDE_LAYOUT_XML)
        zf.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>
</Relationships>""")

        for idx, sl in enumerate(slides, start=1):
            zf.writestr(f"ppt/slides/slide{idx}.xml", sl.to_xml())
            img_rels = "\n".join(
                f'  <Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/{media_map[p]}"/>'
                for rid, p in sl.images
            )
            zf.writestr(f"ppt/slides/_rels/slide{idx}.xml.rels", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rIdLayout" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
{img_rels}
</Relationships>""")


def verify_openxml_strict(pptx_path: Path) -> tuple[int, int]:
    """Kiểm tra cú pháp XML, liên kết ảnh và thứ tự thẻ spPr chuẩn ECMA-376 trên mọi slide."""
    ns = {
        "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
        "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    }
    allowed_sppr_order = {"xfrm": 0, "prstGeom": 1, "noFill": 2, "solidFill": 2, "gradFill": 2, "ln": 3, "effectLst": 4}
    with zipfile.ZipFile(pptx_path, "r") as zf:
        names = set(zf.namelist())
        xml_parts = [n for n in names if n.endswith(".xml") or n.endswith(".rels")]
        shape_count = 0
        for part in xml_parts:
            root = ET.fromstring(zf.read(part))
            if part.startswith("ppt/slides/slide") and part.endswith(".xml"):
                for sppr in root.findall(".//p:spPr", ns):
                    ranks = []
                    for child in sppr:
                        local = child.tag.split("}")[-1]
                        if local in allowed_sppr_order:
                            ranks.append(allowed_sppr_order[local])
                    assert ranks == sorted(ranks), f"Invalid spPr child order in {part}: {ranks}"
                    shape_count += 1
        media_files = [n for n in names if n.startswith("ppt/media/")]
        assert len(media_files) >= 2, f"Missing embedded media: {media_files}"
    return len(xml_parts), shape_count


def main() -> None:
    slides = build_16_slides()
    target_path = OUT_PPTX
    try:
        write_pptx(slides, target_path)
    except PermissionError:
        target_path = ROOT / "DASAN_OJT1_Group5_Presentation_Updated.pptx"
        write_pptx(slides, target_path)
        print(f"[WARN] {OUT_PPTX.name} đang được mở trong PowerPoint/WPS -> Đã xuất ra {target_path.name}")
    xml_cnt, shp_cnt = verify_openxml_strict(target_path)
    print(f"[OK] Đã xuất thành công bộ Slide Cosmic Glassmorphism 16 trang -> {target_path}")
    print(f"     Dung lượng: {target_path.stat().st_size:,} bytes | {xml_cnt} XML parts | {shp_cnt} vector shapes & 3D illustrations verified!")


if __name__ == "__main__":
    main()
