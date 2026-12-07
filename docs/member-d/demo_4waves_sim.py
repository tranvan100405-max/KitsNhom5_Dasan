#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""demo_4waves_sim.py — Mô phỏng trực quan kịch bản triển khai 4 Wave (1% -> 10% -> 50% -> 100%) & Auto-Pause.

Chạy ngay bằng Python chuẩn (không cần cài thư viện ngoài):
  python docs/member-d/demo_4waves_sim.py                        # Kịch bản chuẩn (Happy Path) 50.000 máy
  python docs/member-d/demo_4waves_sim.py --scenario autopause   # Kịch bản sự cố Auto-Pause tại Wave 3
  python docs/member-d/demo_4waves_sim.py --devices 500 --fast   # Chạy nhanh với 500 máy
"""

from __future__ import annotations

import argparse
import math
import random
import sys
import time


def pause(sec: float, fast: bool) -> None:
    if not fast:
        time.sleep(sec)


def banner(title: str) -> None:
    line = "=" * 78
    print(f"\n{line}\n  {title}\n{line}")


def run_simulation(total_devices: int, scenario: str, max_concurrent: int, fast: bool, seed: int) -> None:
    rng = random.Random(seed)
    threshold_pct = 5.0
    min_success_pct = 95.0

    # Phân bổ 4 Wave cộng dồn 1% -> 10% -> 50% -> 100% (tỷ lệ thực: 1% / 9% / 40% / 50%)
    w1 = max(1, round(total_devices * 0.01))
    w2 = max(1, round(total_devices * 0.10) - w1)
    w3 = max(1, round(total_devices * 0.50) - w1 - w2)
    w4 = max(1, total_devices - w1 - w2 - w3)

    waves = [
        (1, "1%  (Canary)", w1, "Lab / noi bo ISP + da Hardware Revisions | LOAI TRU VIP", "2-4h"),
        (2, "10% (Early) ", w2, "Ho dan pho thong 1-2 Region kiem tai CDN | LOAI TRU VIP", "2h"),
        (3, "50% (Broad) ", w3, "Mo rong dien rong lien vung nhieu ISP PoP", "2h"),
        (4, "100% (Full) ", w4, "Toan bo may con lai + nhom VIP (trong maintenanceWindow)", "-"),
    ]

    banner(
        f"DASAN FIRMWARE ROLLOUT — MO PHONG 4 WAVE ({total_devices:,} ONT DASAN-H660GM | v2.3.0 -> v2.4.1)"
    )
    print(f"  Kich ban           : {'HAPPY PATH (4/4 Wave COMPLETED)' if scenario == 'happy' else 'SU CO WAVE 3 -> AUTO-PAUSE + AI ADVISORY'}")
    print(f"  Failure Threshold  : {threshold_pct:.1f}%  |  Promotion Gate: >= {min_success_pct:.1f}% + Soak Time")
    print(f"  Download Semaphore : sem:campaign:cmp-01 = {max_concurrent} concurrent slots (Q6)")
    pause(0.8, fast)

    print("\n[STEP 1 - BAT DAU (DRAFT -> RUNNING)]")
    print("  -> Operator goi POST /api/campaigns       => Status: DRAFT + 4 campaign_waves (PENDING)")
    print("  -> Operator goi PATCH /campaigns/cmp-01/start")
    print("     * Acquire Redis Distributed Lock: lock:group:grp-hanoi [OK]")
    print("     * Check Compatibility Q8 (model, versionCode 20300 < 20401, APPROVED) [OK]")
    print(f"     * Pre-seed snapshot {total_devices:,} device_tasks (PENDING) + Partial UK uq_active_device_task [OK]")
    print(f"     * Init Redis Semaphore = {max_concurrent} slots & Release Lock [OK]")
    print(f"  => Campaign = RUNNING | Wave 1 = RUNNING (deadlineAt = +24h)")
    pause(0.9, fast)

    cum_success = 0
    cum_fail = 0
    cum_rb = 0
    cum_to = 0

    for order, pct_lbl, count, sel_rule, soak in waves:
        banner(f"WAVE {order} — {pct_lbl} | So luong: {count:,} may (~{count * 50 / 1000:.2f} GB)")
        print(f"  [Chon thiet bi] {sel_rule}")
        print(f"  [Bao danh]      Pull Check-in 300s +/- 30s Jitter | Cap toi da {min(count, max_concurrent)} slots/luot")
        pause(0.6, fast)

        # Kịch bản sự cố Auto-Pause tại Wave 3
        if scenario == "autopause" and order == 3:
            sample_n = max(50, min(count, 60))
            rb_n = max(18, round(sample_n * 0.33))
            ok_n = sample_n - rb_n
            fail_rate = (rb_n / sample_n) * 100.0
            in_flight = min(count - sample_n, max_concurrent)
            pending_left = max(0, count - sample_n - in_flight)

            print(f"  [Dien bien]     Lo phan cung cu tai vung moi bi boot-loop tren Bank B!")
            print(f"                  Hardware Watchdog tu dong quay ve Bank A -> bao ROLLED_BACK (no retry)")
            pause(0.7, fast)
            print(f"\n  [AUTO-PAUSE WORKER (30s loop)]")
            print(f"     * Co mau da ket thuc Wave 3 : N = {sample_n} >= Cold-Start Guard (50) [DAT]")
            print(f"     * FailureRate (rieng Wave 3): {rb_n} / {sample_n} = {fail_rate:.2f}% > {threshold_pct:.1f}% [VUOT NGUONG!]")
            print(f"       (Khong bi {cum_success:,} may SUCCESS cua Wave 1-2 pha loang theo quy uoc Q3)")
            print(f"  => [PHANH KHAN CAP] Campaign = PAUSED | Wave 3 = PAUSED + ghi audit_logs (actorType=SYSTEM)")
            print(f"  => [In-Flight Safety] {in_flight:,} may dang tai/flash chay not an toan;")
            print(f"                        {pending_left:,} may PENDING (va {w4:,} may Wave 4) nhan NO_TASK!")
            pause(0.7, fast)
            print(f"\n  [AI ERROR LOG CLASSIFIER (Read-Only Advisory - Option C)]")
            print(f"     * SQL Aggregator an danh SN-#### -> LLM (Prompt v2) -> validate_output.py [PASS 0 loi]")
            print(f"     * Goi y cho OPERATOR: rootCauseGroup = BOOT_VERIFY (severity = HIGH, confidence = 0.90)")
            print(f"                           suggestedAction = recommend_review_firmware (Human-in-the-Loop)")
            print(f"\n  => KET QUA: Da bao ve an toan {pending_left + w4:,} thiet bi phia sau (bao gom toan bo nhom VIP)!")
            return

        # Nhánh thành công (Happy Path)
        retried_ok = max(1, round(count * rng.uniform(0.01, 0.025)))
        rb = round(count * rng.uniform(0.002, 0.006))
        final_fail = round(count * rng.uniform(0.002, 0.005))
        offline_to = round(count * (0.012 if order == 4 else 0.004))
        success = max(0, count - rb - final_fail - offline_to)

        # Kiểm tra Cold-Start Guard & FailureRate theo Q3/Q4
        terminal = success + rb + final_fail + offline_to
        success_rate = (success / terminal) * 100.0 if terminal else 100.0
        failure_rate = ((rb + final_fail + offline_to) / terminal) * 100.0 if terminal else 0.0
        dl_batches = math.ceil(count / max_concurrent)
        est_dl_min = (count * 50) / (min(count, max_concurrent) * 5 * 60)

        print(f"  [Thuc thi]      {dl_batches} luot tai (<= {max_concurrent} slots, nha slot ngay khi DOWNLOADED - Q6) ~ {est_dl_min:.1f} phut tai")
        print(f"                  Loi mang tam thoi: {retried_ok:,} luot -> tu dong retry 1'->5'->15' thanh cong (khong tinh FailureRate - Q4)")
        pause(0.5, fast)
        print(f"  [Ket qua Wave]  SUCCESS: {success:,} | ROLLED_BACK: {rb:,} | FAILED(final): {final_fail:,} | TIMEOUT(offline): {offline_to:,}")
        print(f"                  SuccessRate = {success_rate:.2f}% (>= {min_success_pct:.0f}%) | FailureRate = {failure_rate:.2f}% (<= {threshold_pct:.0f}%)")

        if order < 4:
            print(f"  [Promotion Gate] Ngam Soak Time ({soak}) kiem tra memory leak / PPPoE ... [ON DINH]")
            print(f"  => Wave {order} = COMPLETED  --->  Tu dong mo Wave {order + 1} (RUNNING, deadlineAt = +24h)")
        else:
            print(f"  [Deadline Q7]   {offline_to:,} may OFFLINE qua 24h -> TIMEOUT (WAVE_DEADLINE_EXCEEDED), khong treo chien dich")
            print(f"  => Wave 4 = COMPLETED  --->  CAMPAIGN = COMPLETED! (Giai phong Redis Semaphore + ghi audit_logs)")

        cum_success += success
        cum_fail += final_fail
        cum_rb += rb
        cum_to += offline_to
        pause(0.6, fast)

    banner("TONG KET CHIEN DICH 4 WAVE (COMPLETED)")
    total_term = cum_success + cum_fail + cum_rb + cum_to
    print(f"  Tong thiet bi muc tieu : {total_devices:,} may (tong luu luong ~{total_devices * 50 / 1000:.2f} GB)")
    print(f"  SUCCESS                : {cum_success:,} ({cum_success / total_term * 100:.2f}%)")
    print(f"  ROLLED_BACK (Bank A)   : {cum_rb:,} (Watchdog tu cuu, 0 may bi brick)")
    print(f"  FAILED (het 3 retry)   : {cum_fail:,}")
    print(f"  TIMEOUT (OFFLINE >24h) : {cum_to:,}")
    print(f"  So may bi brick        : 0  |  So xung dot active task (409): 0")


def main() -> None:
    parser = argparse.ArgumentParser(description="Mo phong kich ban 4 Wave (1% -> 10% -> 50% -> 100%) & Auto-Pause")
    parser.add_argument("--devices", type=int, default=50000, help="Tong so thiet bi muc tieu (mac dinh 50000)")
    parser.add_argument("--max-concurrent", type=int, default=500, help="Gioi han slot tai song song (mac dinh 500)")
    parser.add_argument("--scenario", choices=["happy", "autopause"], default="happy",
                        help="happy = hoan tat 4/4 Wave; autopause = su co tai Wave 3 kich hoat Auto-Pause")
    parser.add_argument("--fast", action="store_true", help="Chay khong nghi giua cac buoc")
    parser.add_argument("--seed", type=int, default=2026, help="Random seed co dinh")
    args = parser.parse_args()
    run_simulation(args.devices, args.scenario, args.max_concurrent, args.fast, args.seed)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
