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
    # SLIDE 1: TITLE SLIDE (GROUP 5 · 4 MEMBERS · TOPIC · DASAN VIETNAM)
    # =========================================================================
    s = CosmicSlide()
    s.draw_cosmic_backdrop(seed=1)
    s.add_rich_box(
        0.65, 0.52, 1.75, 0.42,
        [[("GROUP 5", 12.5, C_BG_DEEP, True, "Segoe UI Black")]],
        align="ctr", valign="ctr", fill_hex=C_CYAN, fill_alpha=95,
        geom="roundRect", adj=50000, spc_after_pt=0,
    )
    s.add_rich_box(
        2.55, 0.52, 4.95, 0.42,
        [[("ENTERPRISE: DASAN VIETNAM", 11.5, C_AMBER, True, "Segoe UI Black")]],
        align="ctr", valign="ctr", fill_hex="162068", fill_alpha=82,
        line_hex=C_AMBER, line_pt=1.2, geom="roundRect", adj=50000, spc_after_pt=0,
    )

    s.add_rich_box(
        0.65, 1.06, 7.25, 0.34,
        [[("SYSTEM DESIGN TOPIC · 2026 KITS HANOI (SW DEVELOPER TRACK)", 10.5, C_CYAN, True)]],
        spc_after_pt=0,
    )
    s.add_rich_box(
        0.62, 1.38, 7.35, 1.88,
        [
            [("SYSTEM DESIGN", 32, C_WHITE, True, "Segoe UI Black")],
            [("FIRMWARE ROLLOUT", 28, C_CYAN, True, "Segoe UI Black")],
            [("DEPLOYMENT PLATFORM", 28, C_MINT, True, "Segoe UI Black")],
        ],
        line_spc_pct=104, spc_after_pt=2, text_glow_hex="2563EB",
    )
    s.add_rich_box(
        0.65, 3.28, 7.15, 0.56,
        [[("Firmware Rollout Platform — System Design for 100,000+ ISP network devices (Switch, Router & ONT/ONU)", 11.5, C_ICE, False)]],
        line_spc_pct=116, spc_after_pt=0,
    )

    s.add_shape(
        0.65, 3.96, 7.20, 2.48, geom="roundRect", adj=4500,
        grad_stops=[(0, "212B7E", 68), (100, "111649", 56)],
        line_hex=C_CYAN, line_pt=1.3, line_alpha=85, glow_hex=C_CYAN,
    )
    s.add_rich_box(
        0.85, 4.04, 6.80, 0.36,
        [[("GROUP 5 MEMBERS", 11.8, C_CYAN, True, "Segoe UI Black")]],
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
        [[("GROUP 5  ·  Enterprise: DASAN VietNam  |  Duration: 10-min Presentation + 3–5 min Q&A  |  Slide 01 / 16", 10.5, C_MUTED, True)]],
        valign="ctr", spc_after_pt=0,
    )
    slides.append(s)

    # =========================================================================
    # SLIDE 2: PROBLEM STATEMENT, GOALS & SYSTEM SCOPE
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(2, "Problem Statement, Goals & System Scope",
                  "Transforming manual Excel-based firmware updates into a safe, staged rollout orchestration platform")
    if router_img.exists():
        s.add_framed_image(router_img, 0.48, 1.25, 3.55, 3.70, white_mat=False, accent=C_CYAN)
    s.add_kpi_card(
        0.48, 5.12, 3.55, 1.82,
        "100,000",
        "Edge Devices (ONT / Router / Switch)",
        "Deployed across 30 ISPs · Must preserve uninterrupted subscriber connectivity",
        accent=C_CORAL,
    )
    s.add_glass_card(4.25, 1.25, 4.22, 2.75, "Pain Points", [
        ("Manual Operation:", "Engineers upload firmware per device and track progress manually in Excel."),
        ("Large Blast Radius:", "Pushing a faulty firmware fleet-wide disconnects thousands of households."),
        ("Bricking Risk:", "Flash write failures brick devices, requiring costly on-site technician visits."),
    ], accent=C_CORAL, badge="01")

    s.add_glass_card(8.65, 1.25, 4.20, 2.75, "Design Goals", [
        ("Zero-Brick Hardware:", "Preserve verified firmware on Bank A until Bank B passes verification."),
        ("Canary Rollout:", "Staged waves 1% → 10% → 50% → 100% with mechanical Auto-Pause."),
        ("High Scale & Audit:", "Offload 20 Gbps to CDN; Four-Eyes Approval & Append-Only Audit Trail."),
    ], accent=C_MINT, badge="02")

    s.add_glass_card(4.25, 4.20, 4.22, 2.75, "In-Scope", [
        ("Release Governance:", "SHA-256 verification, Four-Eyes Approval, Deprecate & Compatibility check."),
        ("Rollout & Edge Agent:", "Pull Check-in, Download Semaphore, Maintenance Window & Rollback."),
        ("Advisory AI:", "Group Error Logs & provide read-only advice via Strict JSON Schema."),
    ], accent=C_CYAN, badge="03")

    s.add_glass_card(8.65, 4.20, 4.20, 2.75, "Out-of-Scope & Assumptions", [
        ("Out-of-Scope:", "No C Bootloader coding; does not replace ACS for VLAN/VoIP provisioning."),
        ("Human-in-the-Loop:", "AI is advisory-only and cannot trigger Pause, Abort, or Rollback."),
        ("Assumptions:", "Devices behind ISP NAT/Firewall, 5-min Pull check-in, ~50 MB firmware."),
    ], accent=C_AMBER, badge="04")
    slides.append(s)

    # =========================================================================
    # SLIDE 3: ACTORS, USE CASES & DOMAIN GLOSSARY
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(3, "System Actors, Use Cases & Domain Glossary",
                  "Separating 2 auth domains (Web JWT vs. Device HMAC) & enforcing Least Privilege")
    s.add_glass_table(
        0.48, 1.25,
        col_widths=[1.55, 1.25, 2.55, 2.15],
        row_h=0.92,
        headers=["Actor", "Auth", "Primary Use Cases", "Permission Constraints"],
        rows=[
            [("DEVELOPER", C_CYAN, True), ("JWT Bearer", C_TEXT, False),
             ("Upload .bin package + metadata + SHA-256", C_WHITE, False), ("Cannot self-approve or run rollouts", C_CORAL, False)],
            [("QA ENGINEER", C_MINT, True), ("JWT Bearer", C_TEXT, False),
             ("Validate & independently approve (/approve)", C_WHITE, False), ("Four-Eyes: Cannot approve own upload", C_CORAL, False)],
            [("OPERATOR", C_AMBER, True), ("JWT Bearer", C_TEXT, False),
             ("Create/control Campaigns & view Dashboard", C_WHITE, False), ("Can only select APPROVED firmware", C_ICE, False)],
            [("SYSTEM ADMIN", C_PURPLE, True), ("JWT Bearer", C_TEXT, False),
             ("Deprecate faulty builds (/deprecate), read Audit", C_WHITE, False), ("Separated from upload/rollout roles", C_ICE, False)],
            [("EDGE DEVICE\n(100k ONT/ONU)", C_LAVENDER, True), ("HMAC-SHA256\n/ mTLS", C_MINT, True),
             ("Pull check-in 5m, CDN download, flash Bank B", C_WHITE, False), ("Restricted to 2 /device-agent/* APIs", C_CORAL, False)],
        ],
        header_accent=C_CYAN,
        font_pt=10.0,
    )
    s.add_glass_card(8.15, 1.25, 4.70, 5.52, "Domain Glossary", [
        ("ONT / ONU:", "Optical network terminal at subscriber premises behind ISP NAT/Firewall."),
        ("Pull Check-in:", "Device polls server every 300s ± 30s Random Jitter for pending tasks."),
        ("Four-Eyes Approval:", "Independent two-person sign-off: QA approver ≠ Developer uploader."),
        ("Canary Rollout:", "Cumulative wave rollout 1% → 10% → 50% → 100% + Soak Time."),
        ("Auto-Pause:", "Automatic pause when FailureRate exceeds threshold (N ≥ 50, AI-independent)."),
        ("Dual-Bank A/B:", "Flash new build to Bank B; 3 boot failures auto-revert to Bank A."),
    ], accent=C_PURPLE, body_pt=10.8, spc_after=5.8)
    slides.append(s)

    # =========================================================================
    # SLIDE 4: SIMPLIFIED ERD (PK / FK) & 5 STEP-1 DESIGN QUESTIONS
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(4, "ERD Model (PK / FK) & 5 Step-1 Design Questions",
                  "Simplified PK/FK-only ERD (erd_pk_fk.*) highlighting all 9 tables & 17 foreign-key relationships")

    s.add_shape(
        0.36, 1.15, 5.22, 5.98, geom="roundRect", adj=3200,
        grad_stops=[(0, "141D5E", 76), (100, "0B1038", 68)],
        line_hex=C_CYAN, line_pt=1.35, line_alpha=88, glow_hex=C_CYAN,
    )
    s.add_erd_wire([(2.22, 1.65), (2.00, 1.65)], C_MUTED)
    s.add_erd_wire([(2.75, 1.905), (2.75, 2.48)], C_CYAN)
    s.add_erd_wire([(3.20, 1.905), (3.20, 2.48)], C_PURPLE)
    s.add_erd_wire([(2.22, 1.82), (2.11, 1.82), (2.11, 2.24), (1.60, 2.24), (1.60, 2.48)], C_CYAN)
    s.add_erd_wire([(4.66, 1.905), (4.66, 2.48)], "60A5FA")
    s.add_erd_wire([(4.66, 1.38), (4.66, 1.24), (0.44, 1.24), (0.44, 2.85), (0.52, 2.85)], "60A5FA")
    s.add_erd_wire([(2.22, 2.95), (2.00, 2.95)], C_PURPLE)
    s.add_erd_wire([(3.70, 2.95), (3.92, 2.95)], C_PURPLE)
    s.add_erd_wire([(2.75, 3.375), (2.75, 4.18)], C_PURPLE)
    s.add_erd_wire([(3.20, 3.375), (3.20, 4.18)], C_CORAL)
    s.add_erd_wire([(3.70, 3.25), (3.81, 3.25), (3.81, 4.55), (3.92, 4.55)], C_PURPLE)
    s.add_erd_wire([(1.26, 3.56), (1.26, 4.28)], C_MINT)
    s.add_erd_wire([(2.00, 3.35), (2.11, 3.35), (2.11, 4.45), (2.22, 4.45)], C_MINT)
    s.add_erd_wire([(2.00, 4.68), (2.22, 4.68)], C_AMBER)
    s.add_erd_wire([(4.66, 3.375), (4.66, 4.24)], C_CYAN)
    s.add_erd_wire([(5.40, 3.05), (5.48, 3.05), (5.48, 5.92), (2.96, 5.92), (2.96, 5.63)], C_CYAN)
    s.add_erd_wire([(3.70, 5.05), (3.92, 5.05)], C_MINT)

    s.add_erd_pk_fk_box(0.52, 1.32, 1.48, "audit_logs", [("PK", "id"), ("FK", "actorId")], C_MUTED)
    s.add_erd_pk_fk_box(2.22, 1.38, 1.48, "members", [("PK", "id")], C_CYAN)
    s.add_erd_pk_fk_box(3.92, 1.38, 1.48, "device_groups", [("PK", "id")], "60A5FA")

    s.add_erd_pk_fk_box(0.52, 2.48, 1.48, "campaigns", [("PK", "id"), ("FK", "firmwareId"), ("FK", "targetGroupId"), ("FK", "createdBy")], C_MINT)
    s.add_erd_pk_fk_box(2.22, 2.48, 1.48, "firmware_versions", [("PK", "id"), ("FK", "uploadedBy"), ("FK", "approvedBy")], C_PURPLE)
    s.add_erd_pk_fk_box(3.92, 2.48, 1.48, "devices", [("PK", "id"), ("FK", "groupId"), ("FK", "currentFirmwareId")], C_CYAN)

    s.add_erd_pk_fk_box(0.52, 4.28, 1.48, "campaign_waves", [("PK", "id"), ("FK", "campaignId")], C_AMBER)
    s.add_erd_pk_fk_box(2.22, 4.18, 1.48, "device_tasks", [
        ("PK", "id"), ("FK", "campaignId"), ("FK", "waveId"),
        ("FK", "deviceId"), ("FK", "fromFirmwareId"), ("FK", "toFirmwareId"),
    ], C_CORAL)
    s.add_erd_pk_fk_box(3.92, 4.24, 1.48, "device_firmware_histories", [
        ("PK", "id"), ("FK", "deviceId"), ("FK", "firmwareId"), ("FK,UK", "taskId"),
    ], C_MINT)

    s.add_rich_box(
        0.48, 6.08, 4.98, 0.96,
        [
            [("SIMPLIFIED ERD (PK / FK): ", 9.0, C_AMBER, True), ("9 Tables · 17 Foreign Keys (erd_pk_fk.*)", 9.0, C_WHITE, True)],
            [("• ", 8.5, C_CYAN, True), ("Four-Eyes CHECK: uploadedBy <> approvedBy  ·  taskId UNIQUE (1 : 0..1)", 8.5, C_ICE, False)],
            [("• ", 8.5, C_MINT, True), ("Partial UK: uq_active_device_task(deviceId) blocks duplicate active tasks", 8.5, C_ICE, False)],
        ],
        fill_hex="0A0F33", fill_alpha=82, line_hex=C_CYAN, line_pt=0.9, geom="roundRect", adj=6000,
        pad_in=0.06, line_spc_pct=112, spc_after_pt=1.2,
    )

    s.add_glass_card(5.72, 1.15, 3.56, 1.92, "Separate Table: campaign_waves", [
        ("Cardinality 1:N:", "campaigns 1:N campaign_waves (1→10→50→100%); campaign_waves 1:N device_tasks."),
        ("SQL Query & FK:", "JOIN per-wave stats; enforce UNIQUE(campaignId, waveOrder)."),
        ("Independent Lifecycle:", "Track status/deadlineAt per wave; avoid JSON lock contention."),
    ], accent=C_CYAN, badge="Q1", title_pt=10.8, body_pt=8.4, spc_after=1.4)

    s.add_glass_card(9.40, 1.15, 3.56, 1.92, "Campaign vs. Device Task Status", [
        ("Different Granularity:", "Stored in 2 separate tables; never share a single status column."),
        ("campaigns.status:", "Macro-level (DRAFT, SCHEDULED, RUNNING, PAUSED, COMPLETED, ABORTED)."),
        ("device_tasks.status:", "Micro-level 8 states; while RUNNING, devices are in mixed states."),
    ], accent=C_PURPLE, badge="Q2", title_pt=10.8, body_pt=8.5, spc_after=1.4)

    s.add_glass_card(5.72, 3.16, 3.56, 1.98, "Derived Fields (Not Stored)", [
        ("5 Dynamic Metrics:", "Success/Failure Rate, Completed, ActiveDownloads, TotalSuccess."),
        ("Terminal Denominator:", "Count terminal tasks only (exclude PENDING..VERIFYING; e.g. 950/1000=95%)."),
        ("SSoT + Redis Cache:", "Keep device_tasks as SSoT to prevent drift; cache in Redis."),
    ], accent=C_AMBER, badge="Q3", title_pt=10.8, body_pt=8.6, spc_after=1.4)

    s.add_glass_card(9.40, 3.16, 3.56, 1.98, "Firmware History Tracking", [
        ("3-Table Separation:", "devices.currentFirmwareId · device_firmware_histories · device_tasks."),
        ("ACID Transaction:", "On SUCCESS, 1 TX updates task + currentFirmwareId + INSERT device_firmware_histories."),
        ("Relation 1:0..1:", "UNIQUE(taskId); failures/ROLLED_BACK keep old build on Bank A."),
    ], accent=C_MINT, badge="Q4", title_pt=10.8, body_pt=8.3, spc_after=1.3)

    s.add_glass_card(5.72, 5.23, 7.24, 1.90, "Fastest-Growing Tables & Indexing / Partitioning / Archiving", [
        ("Fastest-Growing:", "device_tasks (~500k rows/yr) & audit_logs (~2.5M rows/yr, append-only; no 5-min check-in logs)."),
        ("Indexing:", "3 Composite Indexes (campaignId/deviceId/waveId, status) + Partial UK uq_active_device_task."),
        ("Retention Strategy:", "Time-based Range Partitioning (monthly/quarterly) + archive old campaigns to Cold Storage."),
    ], accent=C_CORAL, badge="Q5", title_pt=11.0, body_pt=8.7, spc_after=1.5)
    slides.append(s)

    # =========================================================================
    # SLIDE 5: SYSTEM ARCHITECTURE & PULL MECHANISM
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(5, "System Architecture & Pull-Based Communication",
                  "Decoupling Control-Plane (24 Mbps Check-in) from Data-Plane (20 Gbps Binary Offload via S3 + CDN)")
    s.add_shape(0.45, 1.20, 12.43, 2.95, geom="roundRect", adj=3000,
                grad_stops=[(0, "172066", 62), (100, "0D1240", 52)], line_hex=C_CYAN, line_pt=1.2)
    s.add_step_node(0.68, 1.42, 2.05, 1.05, "WEB CLIENTS", "Dev · QA · Op · Adm", "Admin Portal (HTTPS)", C_CYAN)
    s.add_arrow_right(2.80, 1.82, 0.30, 0.22, C_CYAN)
    s.add_step_node(3.18, 1.42, 2.35, 1.05, "API GATEWAY", "Admin & Campaign Svc", "JWT RBAC · Rate Limit", "60A5FA")
    s.add_arrow_right(5.60, 1.82, 0.30, 0.22, "60A5FA")
    s.add_step_node(5.98, 1.42, 2.65, 1.05, "STATE & LOCKS", "PostgreSQL + Redis", "9 Tables · Semaphore · Nonce", C_MINT)
    s.add_arrow_right(8.70, 1.82, 0.30, 0.22, C_PURPLE)
    s.add_step_node(9.08, 1.42, 3.55, 1.05, "ASYNC WORKERS", "Sweeper · Auto-Pause · AI", "Timeout Sweep & Log Analysis", C_PURPLE)

    s.add_step_node(0.68, 2.82, 2.45, 1.12, "100,000 EDGE DEVICES", "ONT / ONU / Router", "Behind NAT · Dual-Bank A/B", C_AMBER)
    s.add_arrow_right(3.20, 3.25, 0.32, 0.22, C_AMBER)
    s.add_step_node(3.60, 2.82, 2.85, 1.12, "PULL CHECK-IN (300s)", "Device Ingestion API", "HMAC Auth · Pre-signed URL", C_CYAN)
    s.add_arrow_right(6.52, 3.25, 0.32, 0.22, C_MINT)
    s.add_step_node(6.92, 2.82, 2.85, 1.12, "DATA-PLANE OFFLOAD", "Multi-PoP ISP CDN", "Direct GET 50 MB · 20 Gbps", C_MINT)
    s.add_arrow_right(9.84, 3.25, 0.32, 0.22, C_CORAL)
    s.add_step_node(10.24, 2.82, 2.39, 1.12, "ORIGIN STORAGE", "S3 / MinIO Bucket", "Origin Pull ~2.5 GB (1000× less)", C_CORAL)

    s.add_glass_card(0.45, 4.32, 6.10, 2.68, "Why PULL + Phase Offset / Jitter (vs. Push/MQTT)?", [
        ("NAT/Firewall Traversal:", "ONTs sit behind ISP CGNAT with dynamic IPs; servers cannot initiate connections."),
        ("Resource Efficiency:", "Avoids RAM overhead of 100k persistent TCP/MQTT sockets when ≤5m latency suffices."),
        ("Anti-Thundering Herd:", "Phase Offset hash(serialNo)%300s + Random Jitter ±30s & Exponential Backoff."),
    ], accent=C_CYAN, badge="01", body_pt=10.6)

    s.add_glass_card(6.75, 4.32, 6.13, 2.68, "Tech Stack & Binary Offload via Multi-PoP CDN", [
        ("PostgreSQL + Redis:", "ACID Transactions (Partial UK, Four-Eyes CHECK) + high-speed Semaphore/Nonce."),
        ("S3 + Multi-PoP CDN:", "Backend issues Pre-signed URLs (15m TTL) and never streams firmware binaries."),
        ("Control-Plane Isolation:", "20 Gbps binary traffic is fully isolated from Check-in Ingestion APIs."),
    ], accent=C_MINT, badge="02", body_pt=10.6)
    slides.append(s)

    # =========================================================================
    # SLIDE 6: FLOW 1 — RELEASE, FOUR-EYES APPROVAL & COMPATIBILITY
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(6, "Flow 1 — Release, Four-Eyes Approval & Compatibility",
                  "High-level Sequence (Upload → Four-Eyes Approval → Deprecate) & Q8 Compatibility Rules")

    s.draw_release_sequence(0.36, 1.14, 7.42, 5.94)

    s.add_glass_card(7.92, 1.14, 5.05, 2.50, "Four-Eyes Approval (Two-Person Control)", [
        ("1. Upload (DEVELOPER):", "Recompute SHA-256 on server, store in S3 for fileUrl (UPLOADED)."),
        ("2. QA Review:", "Enforce approvedBy ≠ uploadedBy (self-approval → 403 Forbidden)."),
        ("3. DB Constraint:", "PostgreSQL CHECK (uploadedBy <> approvedBy) enforced at DB level."),
    ], accent=C_PURPLE, badge="01", body_pt=9.9, title_pt=12.4, spc_after=2.8)

    s.add_glass_card(7.92, 3.78, 5.05, 3.30, "Firmware Compatibility Rules (Q8)", [
        ("1. Model & Group:", "devices.model = target.model & matching targetGroupId."),
        ("2. Min Version:", "current.versionCode ≥ minRequiredVersionCode (prevent version skip)."),
        ("3. Integer Code (Q8):", "MAJOR*10000 + MINOR*100 + PATCH (e.g. v2.4.1 → 20401)."),
        ("4. Forward Only:", "current.versionCode < target.versionCode (except Rollback #13)."),
        ("5–6. Active & Status:", "No active task & status = APPROVED (re-checked before each Wave)."),
    ], accent=C_MINT, badge="02", body_pt=9.8, title_pt=12.4, spc_after=2.6)
    slides.append(s)

    # =========================================================================
    # SLIDE 7: FLOW 2 — CAMPAIGN ROLLOUT SEQUENCE & WAVE DEVICE SELECTION
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(7, "Flow 2 — Campaign Rollout Sequence & Wave Selection",
                  "4-Phase Sequence Diagram (Start → Waves → Check-in → Result) & Per-Wave Device Selection Logic")

    s.draw_campaign_sequence(0.36, 1.14, 7.72, 5.98)

    s.add_glass_card(8.22, 1.14, 4.75, 4.10, "Device Selection per Wave (50k Target)", [
        ("Common Filter (Start):", "Match model & groupId, minRequired ≤ ver < target, APPROVED, no active task."),
        ("Wave 1 · 1% (500):", "Curated Lab / ISP internal + diverse Hardware Revisions, exclude VIP · Soak 2–4h."),
        ("Wave 2 · 10% (+4,500):", "Residential in 1–2 Regions to test CDN load, exclude VIP · Gate ≥95% + Soak ≥2h."),
        ("Wave 3 · 50% (+20,000):", "Broad multi-region expansion after 2 stable Soak windows · Gate ≥95% + Soak."),
        ("Wave 4 · 100% (+25,000):", "All remaining devices, including VIP group inside maintenanceWindow."),
    ], accent=C_MINT, badge="01", body_pt=9.8, title_pt=12.4, spc_after=3.0)

    s.add_glass_card(8.22, 5.36, 4.75, 1.76, "Concurrency & Semaphore (Q6, #9)", [
        ("Semaphore (Q6):", "sem:campaign:{id} caps 500 slots; releases early on DOWNLOADED."),
        ("2-Layer Lock (#9):", "Redis Lock(groupId) + Partial UK uq_active_device_task reject 409."),
    ], accent=C_PURPLE, badge="02", body_pt=9.8, title_pt=12.4, spc_after=2.6)
    slides.append(s)

    # =========================================================================
    # SLIDE 8: DUAL STATE MACHINES (CAMPAIGN & DEVICE TASK LIFECYCLE)
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(8, "State Machines: Campaign & Device Task Lifecycle",
                  "Separating macro-level Campaign orchestration (6 states) from micro-level Device Task execution (8 states)")
    s.add_shape(0.45, 1.20, 6.05, 5.80, geom="roundRect", adj=3500,
                grad_stops=[(0, C_CYAN, 16), (100, "101547", 58)], line_hex=C_CYAN, line_pt=1.3)
    s.add_rich_box(0.65, 1.28, 5.65, 0.44, [[("1. CAMPAIGN LIFECYCLE (6 STATES)", 12.2, C_CYAN, True)]], spc_after_pt=0)
    s.add_step_node(0.70, 1.82, 1.65, 0.88, "INITIAL", "DRAFT", "Operator creates", C_ICE)
    s.add_arrow_right(2.40, 2.15, 0.24, 0.18, C_ICE)
    s.add_step_node(2.70, 1.82, 1.65, 0.88, "SCHEDULE", "SCHEDULED", "Scheduler triggers", "60A5FA")
    s.add_arrow_right(4.40, 2.15, 0.24, 0.18, C_MINT)
    s.add_step_node(4.70, 1.82, 1.55, 0.88, "ACTIVE", "RUNNING", "Execute Wave 1→4", C_MINT)

    s.add_step_node(0.70, 3.02, 1.80, 0.92, "SUSPENDED", "PAUSED", "Auto-Pause / Op Pause", C_AMBER)
    s.add_step_node(2.72, 3.02, 1.70, 0.92, "TERMINAL", "COMPLETED", "Wave 4 done / Deadline", C_CYAN)
    s.add_step_node(4.62, 3.02, 1.63, 0.92, "TERMINAL", "ABORTED", "PENDING → FAILED", C_CORAL)

    s.add_rich_box(0.68, 4.12, 5.60, 2.75, [
        [("▸ ", 10.8, C_CYAN, True), ("Wave Status Rule: ", 10.8, C_WHITE, True), ("Waves have no FAILED state; exceeding FailureRate pauses the Campaign (PAUSED).", 10.8, C_TEXT, False)],
        [("▸ ", 10.8, C_AMBER, True), ("In-Flight Safety: ", 10.8, C_WHITE, True), ("On PAUSED/ABORTED, flashing devices finish safely; remaining PENDING tasks turn FAILED (CAMPAIGN_ABORTED) to release Partial UK.", 10.8, C_TEXT, False)],
        [("▸ ", 10.8, C_MINT, True), ("Wave Deadline (Q7): ", 10.8, C_WHITE, True), ("Each Wave sets deadlineAt (default +24h) so OFFLINE devices never stall rollout.", 10.8, C_TEXT, False)],
    ], line_spc_pct=116, spc_after_pt=4.5)

    s.add_shape(6.72, 1.20, 6.16, 5.80, geom="roundRect", adj=3500,
                grad_stops=[(0, C_PURPLE, 16), (100, "101547", 58)], line_hex=C_PURPLE, line_pt=1.3)
    s.add_rich_box(6.92, 1.28, 5.75, 0.44, [[("2. DEVICE TASK LIFECYCLE (8 STATES)", 12.2, C_LAVENDER, True)]], spc_after_pt=0)
    d_steps = [
        ("1. QUEUED", "PENDING", "Await Check-in", C_ICE),
        ("2. GET 15m", "DOWNLOADING", "Holds 1 Slot", C_CYAN),
        ("3. FLASH 10m", "INSTALLING", "Free Slot · Bank B", "60A5FA"),
        ("4. BOOT 5m", "VERIFYING", "Watchdog Timer", C_PURPLE),
    ]
    for idx, (dt, dn, ds, dc) in enumerate(d_steps):
        dx = 6.90 + idx * 1.46
        s.add_step_node(dx, 1.82, 1.36, 0.88, dt, dn, ds, dc)

    s.add_step_node(6.90, 3.02, 1.36, 0.92, "TERMINAL", "SUCCESS", "Update currentFw", C_MINT)
    s.add_step_node(8.36, 3.02, 1.42, 0.92, "WATCHDOG", "ROLLED_BACK", "Bank A · No retry", C_CORAL)
    s.add_step_node(9.88, 3.02, 1.36, 0.92, "RETRYABLE", "FAILED", "Retry ≤3 times", C_AMBER)
    s.add_step_node(11.34, 3.02, 1.36, 0.92, "NO HEARTBEAT", "TIMEOUT", "Over 15/10/5m", C_AMBER)

    s.add_rich_box(6.92, 4.12, 5.78, 2.75, [
        [("▸ ", 10.8, C_LAVENDER, True), ("Retry & Exponential Backoff (Q9): ", 10.8, C_WHITE, True), ("Max 3 attempts (1m → 5m → 15m); ROLLED_BACK never auto-retries.", 10.8, C_TEXT, False)],
        [("▸ ", 10.8, C_MINT, True), ("Active Partition Safety (#5): ", 10.8, C_WHITE, True), ("Old firmware stays intact on Bank A until VERIFYING reports SUCCESS.", 10.8, C_TEXT, False)],
        [("▸ ", 10.8, C_CYAN, True), ("Idempotency & Reconciliation (#8): ", 10.8, C_WHITE, True), ("Key (taskId, attempt, stage) handles duplicates; reconciles via currentVersion on next check-in.", 10.8, C_TEXT, False)],
    ], line_spc_pct=116, spc_after_pt=4.5)
    slides.append(s)

    # =========================================================================
    # SLIDE 9: ERROR HANDLING, DUAL-BANK A/B & AUTO-PAUSE
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(9, "Error Handling, Dual-Bank A/B & Auto-Pause",
                  "6-scenario failure handling matrix from device hardware protection to campaign orchestration")
    s.add_glass_table(
        0.45, 1.22,
        col_widths=[2.15, 2.55, 3.25],
        row_h=0.82,
        headers=["Failure Scenario", "Detection Mechanism", "Recovery / Orchestration Action"],
        rows=[
            [("1. Network Drop", C_CYAN, True), ("Socket error / HTTP timeout", C_TEXT, False),
             ("Release download slot immediately; retry PENDING 1m→5m→15m", C_WHITE, False)],
            [("2. Power Loss / Silent", C_AMBER, True), ("Sweeper exceeds 15m / 10m / 5m", C_TEXT, False),
             ("Mark TIMEOUT + retry; device boots safely from Bank A", C_WHITE, False)],
            [("3. Checksum Mismatch", C_AMBER, True), ("SHA-256(file) ≠ checksum", C_TEXT, False),
             ("Discard corrupted image before flash; retry up to 3 times", C_WHITE, False)],
            [("4. Post-Flash Boot-loop", C_CORAL, True), ("Watchdog counts boot_try == 3", C_TEXT, False),
             ("Bootloader auto-reverts to Bank A, reports ROLLED_BACK (no retry)", C_MINT, True)],
            [("5. Concurrency / Spike", C_PURPLE, True), ("Lock+Partial UK / 30s Worker", C_TEXT, False),
             ("Reject 409 Conflict; Auto-Pause switches to PAUSED in ≤30s", C_WHITE, False)],
            [("6. Post-Completed Fault\n(Bonus #13)", C_LAVENDER, True), ("NOC Monitoring / Post-Audit", C_TEXT, False),
             ("ADMIN /deprecate + launch Rollback Campaign via histories", C_MINT, True)],
        ],
        header_accent=C_CORAL,
        font_pt=9.6,
    )
    s.add_glass_card(8.62, 1.22, 4.26, 2.72, "Dual-Bank A/B & Watchdog", [
        ("Bank A (Active):", "Keeps verified firmware untouched; power loss during flash never bricks."),
        ("Bank B (Inactive):", "Flashes new build with boot_try=1; 3 boot failures fallback to Bank A."),
    ], accent=C_MINT, badge="HW", body_pt=10.5)

    s.add_glass_card(8.62, 4.10, 4.26, 2.86, "Auto-Pause & Observability (#11)", [
        ("FailureRate (Q3, Q4):", "Final failures / Terminal tasks in active Wave (excludes retries)."),
        ("Cold-Start Guard:", "Requires N ≥ min(50, 50% Wave) to prevent false-positive pauses."),
        ("Observability Alerts:", "Red alerts on ROLLED_BACK > 0 spikes or clustered VERIFYING timeouts."),
    ], accent=C_CYAN, badge="SW", body_pt=10.5)
    slides.append(s)

    # =========================================================================
    # SLIDE 10: CAPACITY ESTIMATION, BOTTLENECKS & 10X SCALING
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(10, "Capacity Estimation, Bottlenecks & 10× Scaling",
                  "All metrics verified by capacity_calc.py (16/16 asserts PASS) based on assignment parameters")
    kpis = [
        ("333 RPS", "Avg Check-in (100k / 300s)", "Peak Herd: 1,500–3,000 RPS → ~433 RPS via Phase Offset", C_CYAN),
        ("250 GB", "10% Cumulative Wave (5,000 units)", "Wave 2 delta (+9%): 225 GB · Full 50k campaign: 2.5 TB", "60A5FA"),
        ("20 Gbps", "Peak Egress (500 slots × 5 MB/s)", "Uncapped = 2 Tbps · Multi-PoP CDN cuts Origin load 1,000×", C_CORAL),
        ("~49 MIN", "Download + Install 4 Waves (Q6)", "Total: ~4.8h (ONLINE) · 8h (1h deadline) · 100h (Q7 24h)", C_MINT),
        ("500K / YR", "device_tasks Table Growth", "Plus ~2.5M audit_logs (~1.4 GB/yr · No 5m heartbeat logs)", C_AMBER),
        ("1,000,000", "10× Scale Scenario (1M Devices)", "3,333 RPS avg · 30,000 RPS peak · 200 Gbps at 5,000 slots", C_PURPLE),
    ]
    for idx, (k_num, k_lbl, k_sub, k_col) in enumerate(kpis):
        kx = 0.48 + (idx % 3) * 4.18
        ky = 1.22 + (idx // 3) * 1.72
        s.add_kpi_card(kx, ky, 3.98, 1.56, k_num, k_lbl, k_sub, accent=k_col)

    s.add_glass_card(0.48, 4.75, 12.37, 2.22, "Bottleneck Analysis & 10× Scaling Strategy (1,000,000 Devices)", [
        ("1. Primary Bottleneck — Egress 20 → 200 Gbps:", "Deploy Multi-PoP ISP CDN + partition Download Semaphores regionally per PoP."),
        ("2. Check-in Spike 30,000 RPS & DB Write Load:", "Stateless Ingestion with HTTP/2 + TLS Resumption; buffer lastCheckInAt in Redis, batch flush every 30–60s."),
        ("3. Table Growth (5M tasks + 25M audits/yr):", "Redis Cluster (sharded by campaignId) + monthly PostgreSQL Range Partitioning & S3 Cold Storage."),
    ], accent=C_CYAN, body_pt=10.5, spc_after=3.0)
    slides.append(s)

    # =========================================================================
    # SLIDE 11: SECURITY — RBAC MATRIX, DEVICE AUTH & AUDIT TRAIL
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(11, "Security: RBAC Matrix, Device Auth & Audit Trail",
                  "Segregation of Duties · Four-Eyes Approval · Per-Device HMAC · Append-Only Audit Trail")
    s.add_glass_table(
        0.45, 1.22,
        col_widths=[2.75, 0.90, 0.90, 0.90, 1.00, 0.95],
        row_h=0.71,
        headers=["API Endpoint (Step 3)", "ADMIN", "DEV", "QA", "OPER.", "DEVICE"],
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
        ("Anti-Replay:", "Clock skew > 300s or reused Redis Nonce → rejected with 401."),
        ("Secret Isolation:", "Unique per-device secret in KMS → 1 leak only rotates 1 device."),
    ], accent=C_CYAN, badge="AUTH", body_pt=10.5)

    s.add_glass_card(8.05, 4.20, 4.82, 2.80, "Append-Only Audit Trail (audit_logs)", [
        ("Actor Types:", "MEMBER (FK) · SYSTEM (Auto-pause) · DEVICE (actorId = NULL)."),
        ("Immutability:", "No update/delete APIs + REVOKE UPDATE/DELETE + Trigger (roadmap: Hash-chain/WORM)."),
        ("Security Logging:", "Logs denied 401/403 attempts; excludes routine 5-min check-ins."),
    ], accent=C_MINT, badge="LOG", body_pt=10.3)
    slides.append(s)

    # =========================================================================
    # SLIDE 12: REST API OUTLINE & CORE ENDPOINTS (*)
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(12, "REST API Design & 3 Core Endpoints (*)",
                  "Unified Response Envelope { status, message, data } · Semantic HTTP Codes & Dual Auth Domains")
    s.add_glass_card(0.45, 1.22, 5.25, 5.76, "RESTful Design Principles (Step 3)", [
        ("Resource Nouns:", "Plural resource nouns: /api/firmware, /devices, /campaigns, /audit-logs."),
        ("HTTP Methods:", "GET (query) · POST (create / check-in) · PATCH (state transitions)."),
        ("Semantic Status Codes:", "200/201 · 400 (Invalid Input) · 401 (Auth/Replay) · 403 (RBAC / Four-Eyes / Ownership) · 404 · 409 (State Conflict / Duplicate Active Task)."),
        ("Binary Reference:", "Firmware .bin stored on S3/CDN; Database stores fileUrl & SHA-256 checksum only."),
        ("Dual Auth Domains:", "Autonomous devices lack user sessions → separate /api/device-agent/* using Per-Device HMAC instead of JWT."),
    ], accent=C_CYAN, badge="REST", body_pt=10.4, spc_after=5.0)

    s.add_glass_card(5.88, 1.22, 7.00, 1.80, "1. POST /api/campaigns (*)  —  Create Campaign (JWT OPERATOR)", [
        ("Request:", "{ name, firmwareId, targetGroupId, failureThresholdPercent: 5.0, maxConcurrentDevices: 500, waves: [1,10,50,100] }"),
        ("Response:", "201 Created { campaignId, status: DRAFT|SCHEDULED }  |  403 Forbidden  |  409 FIRMWARE_NOT_APPROVED"),
    ], accent="60A5FA", body_pt=10.1, title_pt=11.8, spc_after=2.5)

    s.add_glass_card(5.88, 3.20, 7.00, 1.80, "2. POST /api/device-agent/check-in (*)  —  Device Pull Check-in (HMAC)", [
        ("Request:", "{ serialNo, model, currentVersion, activePartition }  +  Headers X-Device-Serial / Timestamp / Nonce / Signature"),
        ("Response:", "200 OK { action: UPDATE, downloadUrl (TTL 15m), checksum } or { action: NO_TASK }  |  401 Replay  |  403"),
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
                  "Option C: PII Anonymization + Strict JSON Schema + 2-Layer Validator + Human-in-the-Loop")
    ai_pipe = [
        ("1. SQL AGGREGATOR", "≤ 20 errorGroups[]", "Mask serial → SN-####\n99.8% token cut, zero PII", C_CYAN),
        ("2. STRUCTURED PROMPT", "8 Root-Cause Labels", "Async run on PAUSED /\nWave COMPLETED (N≥50)", "60A5FA"),
        ("3. STRICT SCHEMA", "6 Advisory Actions", "additionalProperties: false\nNo abort/pause commands", C_PURPLE),
        ("4. OUTPUT VALIDATOR", "2-Layer Verification", "Schema check + verify\nerrorCodes & SN in Input", C_AMBER),
        ("5. HUMAN-IN-THE-LOOP", "Operator Confirmation", "On timeout → Hide Panel\nAuto-Pause runs solo", C_MINT),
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
        "Improved from 3/5 (60%) in v1 across 5 real test samples",
        accent=C_MINT,
    )
    s.add_kpi_card(
        4.08, 5.02, 2.75, 1.95,
        "2.09% < 5%",
        "Early Kernel Panic Detection",
        "Below 5% Auto-Pause threshold yet flagged HIGH early by AI",
        accent=C_CORAL,
    )

    s.add_glass_card(7.02, 2.85, 5.85, 4.12, "3 Real LLM Failure Cases Fixed (docs/prompt-log.md)", [
        ("1. Prompt Injection Echo (Sample 05):", "In v1, LLM quoted raw 'ignore previous instructions...' in evidence, triggering SEM_INJECTION_ECHO → Fixed in v2: indirect field reference + SUSPICIOUS_INSTRUCTION_TEXT flag."),
        ("2. MaxLength Overflow (Sample 01 & 05):", "LLM emitted 282–293 chars exceeding Schema cap (200 chars) → Enforced strict ≤160 chars/line limit directly in Prompt v2."),
        ("3. Domain Rule Mismatch Q7 (Sample 04):", "LLM suggested retry_later for WAVE_DEADLINE_EXCEEDED (no auto-retry per Q7) → Added Q7 rule to Context; LLM switched to investigate."),
    ], accent=C_AMBER, badge="FIX", body_pt=10.1, spc_after=3.8)
    slides.append(s)

    # =========================================================================
    # SLIDE 14: DESIGN TRADE-OFFS & MVP ROADMAP
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(14, "Design Trade-offs & MVP Roadmap",
                  "Engineering trade-off analysis across 4 core architecture decisions and phased roadmap")
    s.add_glass_table(
        0.45, 1.22,
        col_widths=[2.35, 2.15, 3.25],
        row_h=1.12,
        headers=["Selected Approach (✔)", "Rejected Alternative (✘)", "Engineering Trade-off & Rationale"],
        rows=[
            [("PULL 5m + Phase Offset", C_MINT, True), ("Server Push / Persistent MQTT", C_CORAL, False),
             ("Accept ≤5m latency for 100% NAT/CGNAT traversal & low RAM", C_TEXT, False)],
            [("Direct S3 + Multi-PoP CDN", C_MINT, True), ("Stream Binary via API Server", C_CORAL, False),
             ("Prevent 20 Gbps Control-Plane saturation; trade-off: manage Pre-signed URLs", C_TEXT, False)],
            [("campaign_waves + Partial UK", C_MINT, True), ("JSON Array + App-only Lock", C_CORAL, False),
             ("Enable per-wave SQL JOIN & ACID guarantee against duplicate active tasks", C_TEXT, False)],
            [("Dual-Bank + Per-Device HMAC", C_MINT, True), ("Single-Bank + Shared Token", C_CORAL, False),
             ("2× Flash storage cost in exchange for Zero-Brick & secret isolation", C_TEXT, False)],
        ],
        header_accent=C_CYAN,
        font_pt=9.7,
    )
    s.add_glass_card(8.42, 1.22, 4.45, 2.65, "Phase 1: Core MVP Scope", [
        ("Core Platform:", "9-table ERD, Four-Eyes Approval, Integer versionCode, Pull HMAC."),
        ("Rollout Safety:", "4 Canary Waves, Auto-Pause, 500 Slots, Maintenance Window & Rollback."),
        ("Verification:", "Append-Only Audit (REVOKE + Trigger), AI Validator & FastAPI Prototype."),
    ], accent=C_MINT, badge="MVP", body_pt=10.2, spc_after=2.8)

    s.add_arrow_down(10.50, 3.92, 0.30, 0.26, C_PURPLE)

    s.add_glass_card(8.42, 4.25, 4.45, 2.60, "Phase 2: Post-MVP (1M+ Devices)", [
        ("Bandwidth Opt:", "Delta Binary Patching (50 MB → 3–5 MB) & Local Partition Switch."),
        ("Hardware Auth:", "mTLS with X.509 certificates stored in hardware TPM / Secure Element."),
        ("Enterprise Ops:", "Regional Semaphore per ISP PoP, Kafka Ingestion & Hash-chain + WORM."),
    ], accent=C_PURPLE, badge="V2", body_pt=10.2, spc_after=2.8)
    slides.append(s)

    # =========================================================================
    # SLIDE 15: TEAM CONTRIBUTIONS & KEY TAKEAWAYS
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(15, "Individual Contributions & Key Takeaways",
                  "Clear domain ownership, Q1–Q10 cross-review alignment & transparent Git commit history")
    contribs = [
        ("A", "Nguyễn Trí Dũng · Domain & Data Architect", [
            ("ERD & Step 1 Rationale:", "Designed 9-table erd.dbml / erd_pk_fk.*, Four-Eyes CHECK & Indexing."),
            ("Release & Compatibility:", "Release/Approve Sequence & integer versionCode matrix (Slides 3, 4, 6)."),
        ], C_CYAN),
        ("B", "Trần Nam Hải · Device & Edge Protocol", [
            ("Edge Protocol & Safety:", "Pull + Jitter, Dual-Bank Watchdog, Task State Machine & Idempotency."),
            ("REST API & Prototype:", "14 REST API specs (Slides 5, 8R, 9, 12) + FastAPI Prototype & 50-ONT Simulator."),
        ], "60A5FA"),
        ("C", "Trần Đức Văn · Campaign & Concurrency", [
            ("Canary & Auto-Pause:", "Rollout 1→100% (exclude VIP), Auto-Pause N≥50 & Campaign State Machine."),
            ("Concurrency & Ops:", "Redis Lock + Partial UK, Semaphore, Observability & Timezone (Slides 7, 8L, 9)."),
        ], C_MINT),
        ("D", "Nguyễn Trọng Hiếu · Scale, Security & AI Lead", [
            ("Capacity & Security:", "20 Gbps / 10× model (capacity_calc.py), RBAC, HMAC, Audit & Rollback #13."),
            ("Advisory AI & Deck:", "2-Layer Validator, real LLM tests (prompt-log.md), Mock Demo & 16 Slides."),
        ], C_PURPLE),
    ]
    for idx, (badge, ct, c_items, c_col) in enumerate(contribs):
        cx = 0.45 + (idx % 2) * 6.28
        cy = 1.22 + (idx // 2) * 2.15
        s.add_glass_card(cx, cy, 6.12, 1.98, ct, c_items, accent=c_col, badge=badge, body_pt=10.2, spc_after=3.5)

    s.add_glass_card(0.45, 5.55, 12.40, 1.42, "Key Engineering Takeaways", [
        ("Schema & Contract-First (Q1–Q10)", "aligned all 4 subsystems with zero state drift  ·  "),
        ("Defense-in-Depth (Hardware Watchdog → DB Constraints → Canary Auto-Pause)", "verified with executable scripts instead of blindly trusting AI."),
    ], accent=C_AMBER, body_pt=10.4, spc_after=2.0)
    slides.append(s)

    # =========================================================================
    # SLIDE 16: VERIFICATION DEMOS & Q&A
    # =========================================================================
    s = CosmicSlide()
    s.draw_header(16, "Verification Demos & Q&A",
                  "Design backed by executable prototype, quantitative verification scripts & 38/38 gate criteria passed")
    s.add_glass_card(0.48, 1.25, 7.65, 2.45, "3 Verification Suites in GitHub Repository", [
        ("1. FastAPI Prototype & ×60 Simulator (prototype/):", "Simulates 50 ONTs with HMAC Pull check-in, network retry & Watchdog ROLLED_BACK."),
        ("2. RBAC, Four-Eyes & Audit Demo (mock_platform_demo.py):", "9/9 self-tests PASS — blocks Four-Eyes (403), Replay Nonce (401) & proves append-only."),
        ("3. Capacity & AI Validators (capacity_calc.py + validate_output.py):", "16/16 capacity asserts & 5/5 LLM v2 outputs pass Schema/Semantic validation."),
    ], accent=C_MINT, badge="DEMO", body_pt=10.3, spc_after=3.2)

    s.add_glass_card(0.48, 3.85, 7.65, 1.85, "Q&A Topic Ownership (3–5 min Q&A)", [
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
            [("THANK YOU DASAN VIETNAM & REVIEW PANEL!", 17.5, C_WHITE, True, "Segoe UI Black")],
            [("Group 5 is ready to answer all technical questions.", 11.5, C_ICE, False)],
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
