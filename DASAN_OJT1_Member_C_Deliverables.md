# HỒ SƠ THIẾT KẾ & BÀN GIAO TỔNG HỢP — THÀNH VIÊN C
## Vai trò: Campaign Engine & Concurrency Engineer
**Đề tài:** Nền tảng Triển khai Cập nhật Firmware (Firmware Rollout Platform) — **DASAN Vietnam (OJT 2026 KITS)**

---

## MỤC LỤC & TỔNG QUAN BÀN GIAO

1. [Tổng quan vai trò, sản phẩm bàn giao & đối chiếu Quy ước Q1–Q10](#0-tổng-quan-vai-trò--đối-chiếu-quy-ước-nhóm-q1q10)
2. [Phần 1: Luồng triển khai chiến dịch & Chiến lược chia đợt Canary Waves (Slide 7)](#phần-1-luồng-triển-khai-chiến-dịch--chiến-lược-chia-đợt-canary-waves-slide-7)
3. [Phần 2: Máy trạng thái Chiến dịch & Đợt cập nhật (Slide 8 - Nửa trái)](#phần-2-máy-trạng-thái-chiến-dịch--đợt-cập-nhật-slide-8---nửa-trái)
4. [Phần 3: Bộ máy Tự động tạm dừng — Auto-Pause Engine (Slide 9)](#phần-3-bộ-máy-tự-động-tạm-dừng--auto-pause-engine-slide-9)
5. [Phần 4: Xử lý Đồng thời & Kiểm soát tải tải xuống (Slide 7 & Slide 9)](#phần-4-xử-lý-đồng-thời--kiểm-soát-tải-tải-xuống-slide-7--slide-9)
6. [Phần 5: Khả năng quan sát (#11) & Khung giờ bảo trì đa múi giờ (Điểm cộng #14)](#phần-5-khả-năng-quan-sát-11--khung-giờ-bảo-trì-đa-múi-giờ-điểm-cộng-14)
7. [Phần 6: Đặc tả API Quản lý Chiến dịch — Bàn giao cho Slide 12](#phần-6-đặc-tả-api-quản-lý-chiến-dịch--bàn-giao-cho-thành-viên-b-slide-12)
8. [Phần 7: Chốt khớp nối liên thành viên (Cross-Review với A, B, D)](#phần-7-chốt-khớp-nối-liên-thành-viên-cross-review-với-a-b-d)
9. [Phần 8: Bullet Points lên Slide, Kịch bản thuyết trình (2.5 phút) & Bộ Q&A phản biện](#phần-8-bullet-points-lên-slide-kịch-bản-thuyết-trình-25-phút--bộ-qa-phản-biện)

---

## 0. TỔNG QUAN VAI TRÒ & ĐỐI CHIẾU QUY ƯỚC NHÓM (Q1–Q10)

* **Trọng trách cốt lõi:** Thiết kế "Bộ não điều phối" đưa bản cập nhật firmware (~50 MB) tới 50.000–100.000 thiết bị mạng (ONT/ONU/Router/Switch) theo từng đợt an toàn, kiểm soát băng thông tải xuống, chống xung đột đồng thời và tự động phanh khẩn cấp khi phát hiện tỷ lệ lỗi bất thường.
* **Trọng số điểm đảm nhận:** **35%** *(20% Điều phối chiến dịch, Canary Wave & Auto-pause + 15% Xử lý đồng thời & Giới hạn tải)*.
* **File sơ đồ nguồn đã hoàn thiện trong repo:**
  * [sequence_campaign_rollout.drawio](file:///C:/Kist/diagrams/sequence_campaign_rollout.drawio) *(Dùng cho Slide 7)*
  * [campaign_state_machine.drawio](file:///C:/Kist/diagrams/campaign_state_machine.drawio) *(Dùng cho Slide 8 — nửa trái)*
* **Bảng đối chiếu tuân thủ Quy ước chốt của nhóm:**

| Mã | Quy ước chung của nhóm | Áp dụng trong thiết kế của Thành viên C |
| :-: | :--- | :--- |
| **Q1** | `rolloutPercentage` là **cộng dồn**: `1% → 10% → 50% → 100%` | Cỡ từng đợt thực tế lần lượt là **1% / 9% / 40% / 50%** tổng thiết bị hợp lệ. |
| **Q2** | `minSuccessRateToProceed` mặc định **95%** + Soak Time ≥ 2h (Wave 1, 2) | Điều kiện bắt buộc tại **Promotion Gate** trước khi mở Wave kế tiếp. |
| **Q3** | Auto-pause tính theo **Wave đang chạy**; Dashboard hiện thêm cộng dồn | Ngăn lỗi mới ở Wave sau bị "pha loãng" bởi số lượng thành công của Wave trước. |
| **Q4** | Chỉ đếm trạng thái **kết thúc cuối cùng** (hết retry) vào `FailureRate` | Task lỗi còn lượt retry (`attemptCount < 3`) quay về `PENDING`, chưa tính vào tử số lỗi. |
| **Q5** | Endpoint `/result` dùng trường `stage` + cập nhật `lastHeartbeatAt` | Đồng bộ bước nhận kết quả ở Sequence Diagram với phần thiết kế của Thành viên B. |
| **Q6** | Slot `maxConcurrentDevices` là **slot tải xuống** (`sem:campaign:{id}`) | Cấp khi `PENDING → DOWNLOADING`; trả ngay khi sang `INSTALLING` (`stage=DOWNLOADED/INSTALLING`) hoặc lỗi/timeout lúc tải. |
| **Q7** | Tạo task cho cả máy `OFFLINE`; mỗi wave có hạn chót `deadlineAt` (24h) | Thiết bị `OFFLINE` nhận task khi online lại; quá `deadlineAt` thì task `PENDING` → `TIMEOUT` (không làm treo chiến dịch). |
| **Q8** | So sánh phiên bản bằng số nguyên `versionCode` & `minRequiredVersionCode` | Dùng trong truy vấn lọc thiết bị đủ điều kiện khi bấm `Start` chiến dịch. |

---

## PHẦN 1: LUỒNG TRIỂN KHAI CHIẾN DỊCH & CHIẾN LƯỢC CHIA ĐỢT CANARY WAVES (SLIDE 7)

### 1.1. Sơ đồ tuần tự: Luồng triển khai chiến dịch (Campaign Rollout)
*(File nguồn: [sequence_campaign_rollout.drawio](file:///C:/Kist/diagrams/sequence_campaign_rollout.drawio))*

```mermaid
sequenceDiagram
    autonumber
    actor OP as Operator
    participant API as Admin / Campaign API
    participant DB as PostgreSQL
    participant RD as Redis (Lock & Semaphore)
    participant CW as Campaign Worker (30s)
    participant DEV as Device Agent (100k ONTs)

    OP->>API: POST /api/campaigns (firmwareId, targetGroupId, waves, failureThresholdPercent, maxConcurrentDevices)
    API->>DB: Lưu campaigns (DRAFT) & campaign_waves (PENDING: 1%, 10%, 50%, 100%)
    API-->>OP: 201 Created (campaignId)

    OP->>API: PATCH /api/campaigns/{id}/start
    API->>RD: Acquire Distributed Lock (lock:group:{targetGroupId})
    API->>DB: Lọc thiết bị hợp lệ (Model khớp, versionCode >= minRequiredVersionCode, không có active task)
    API->>DB: Sinh trước device_tasks (status=PENDING) gán vào Wave 1..4 theo tỷ lệ 1% / 9% / 40% / 50%
    API->>DB: Đổi campaign.status = RUNNING, Wave_1.status = RUNNING (deadlineAt = now + 24h)
    API->>RD: Khởi tạo sem:campaign:{id} = maxConcurrentDevices & Release Lock
    API-->>OP: 200 OK (Wave 1 bắt đầu chạy)

    loop Chu kỳ Check-in mỗi 300s ± 30s (Random Jitter)
        DEV->>API: POST /api/device-agent/check-in + HMAC
        API->>RD: Kiểm tra maintenanceWindow & xin 1 slot từ sem:campaign:{id}
        alt Trong khung bảo trì & Wave đang RUNNING & Còn slot tải
            API->>DB: UPDATE device_tasks SET status = DOWNLOADING WHERE status = PENDING
            API-->>DEV: 200 OK {action: "UPDATE", downloadUrl (Pre-signed 15'), checksum}
        else Ngoài khung bảo trì / Wave chưa mở / Hết slot tải
            API-->>DEV: 200 OK {action: "NO_TASK", nextCheckInSeconds: 300}
        end
        DEV->>API: POST /api/device-agent/tasks/{taskId}/result (stage=DOWNLOADED/INSTALLING -> trả slot tải; cuối: SUCCESS/FAILED/ROLLED_BACK)
    end

    Note over CW,DB: Campaign Worker chạy định kỳ mỗi 30 giây (độc lập với Device Sweeper của B)
    CW->>DB: Thống kê trạng thái cuối của Wave đang RUNNING (cỡ mẫu N >= 50)
    alt FailureRate > failureThresholdPercent
        CW->>DB: Đổi campaign.status = PAUSED, wave.status = PAUSED + ghi audit_logs (actorType=SYSTEM)
        CW-->>OP: Bắn cảnh báo khẩn (WebSocket / Webhook / Email)
    else Mọi task trong Wave kết thúc (hoặc chạm deadlineAt) & SuccessRate >= 95% & Đủ Soak Time
        CW->>DB: Đổi Wave hiện tại = COMPLETED; mở Wave kế tiếp = RUNNING (hoặc Campaign = COMPLETED nếu là Wave cuối)
    end
```

### 1.2. Chiến lược chia đợt cộng dồn & Logic chọn thiết bị (Device Selection)
Với một chiến dịch lớn nhắm tới nhóm **50.000 thiết bị**, hệ thống chia thành 4 đợt cộng dồn:

| Đợt | `rolloutPercentage` (Cộng dồn) | Quy mô tăng thêm | Số lượng máy (trên 50k) | Tiêu chí chọn thiết bị & Mục tiêu kiểm chứng |
| :-: | :-: | :-: | :-: | :--- |
| **Wave 1** *(Canary)* | **1%** | +1% | 500 máy | **Chọn có chủ đích (Không random mù):**<br>• Ưu tiên thiết bị Lab / văn phòng nội bộ ISP và khu dân cư ít nhạy cảm.<br>• Phủ đủ các lô phần cứng (**Hardware Revisions** / năm sản xuất khác nhau).<br>• **Loại trừ tuyệt đối khách hàng VIP** (bệnh viện, ngân hàng, cơ quan nhà nước, kênh thuê riêng Leased Line).<br>• *Soak Time bắt buộc:* **2–4 giờ**. |
| **Wave 2** *(Early)* | **10%** | +9% | 4.500 máy | Mở rộng ra khách hàng hộ gia đình phổ thông ở 1–2 khu vực địa lý (Region) để kiểm chứng tải CDN và độ ổn định diện hẹp; vẫn loại trừ nhóm VIP. *Soak Time:* **≥ 2 giờ**. |
| **Wave 3** *(Broad)* | **50%** | +40% | 20.000 máy | Triển khai diện rộng trên nhiều khu vực sau khi firmware đã chứng minh độ ổn định qua 2 đợt ngâm thử. |
| **Wave 4** *(Full)* | **100%** | +50% | 25.000 máy | Toàn bộ thiết bị đủ điều kiện còn lại (bao gồm cả nhóm khách hàng doanh nghiệp/VIP trong khung giờ bảo trì đã đăng ký). |

### 1.3. Điều kiện thăng hạng đợt (Promotion Gate) & Hạn chót Wave (`deadlineAt`)
Một Wave `k` chỉ được chuyển sang `COMPLETED` để kích hoạt Wave `k+1` khi thỏa mãn **đồng thời 3 điều kiện**:
1. **Hoàn tất xử lý trong Wave (Q7):** Mọi `device_tasks` của Wave đều đã ở trạng thái kết thúc cuối cùng (`SUCCESS`, `ROLLED_BACK`, `FAILED` hết lượt, `TIMEOUT` hết lượt) **HOẶC** thời gian hiện tại đã vượt `wave.deadlineAt` (mặc định `+24h` kể từ lúc mở Wave; các task `PENDING` của thiết bị `OFFLINE` chưa từng check-in sẽ bị đánh `TIMEOUT` với mã `WAVE_DEADLINE_EXCEEDED`, không retry).
2. **Đạt ngưỡng thành công tối thiểu (Q2):**
   $$\text{SuccessRate}_{\text{wave}} = \frac{\text{Count}(\text{SUCCESS})}{\text{Tổng số task trong Wave}} \times 100\% \ge \text{minSuccessRateToProceed} \quad (\text{mặc định } 95\%)$$
   *(Lưu ý: Nếu quá nhiều thiết bị `OFFLINE` làm `SuccessRate < 95%` khi hết hạn `deadlineAt`, chiến dịch sẽ tự động chuyển sang `PAUSED` thay vì mạo hiểm mở Wave tiếp theo!)*
3. **Đủ thời gian ngâm (Soak Time):** `now >= waveLastTaskFinishedAt + soakDuration` (áp dụng 2–4 giờ cho Wave 1 và ≥ 2 giờ cho Wave 2) và không phát sinh cảnh báo `ROLLED_BACK` mới.

### 1.4. Bảng giải trình "TẠI SAO?" (Bảo vệ thiết kế Phần 1)
| Quyết định thiết kế | Lập luận bảo vệ trước Hội đồng |
| :--- | :--- |
| **Tại sao không chọn ngẫu nhiên 100% ở Wave 1 (Canary 1%)?** | Nếu bốc ngẫu nhiên, hệ thống có thể chọn trúng đường truyền của bệnh viện/ngân hàng (vi phạm SLA nghiêm trọng nếu lỗi) hoặc chỉ bốc trúng lô phần cứng mới mà bỏ sót lỗi tương thích driver trên lô phần cứng cũ. Chọn có chủ đích (Nội bộ + Đa dạng Hardware Revision + Trừ VIP) giúp bắt lỗi tối đa với rủi ro kinh doanh thấp nhất. |
| **Tại sao bắt buộc có Soak Time 2–4 giờ dù đã đạt ≥ 95% `SUCCESS`?** | Nhiều lỗi firmware chí mạng như **rò rỉ bộ nhớ (memory leak)**, lỗi rớt phiên PPPoE định kỳ hay quá nhiệt CPU chỉ xuất hiện sau vài giờ chạy tải thực tế, không thể phát hiện ngay ở giây thiết bị vừa reboot xong (`VERIFYING → SUCCESS`). Soak Time là chốt chặn ngăn lỗi âm ỉ lan sang 45.000 thiết bị sau. |
| **Tại sao sinh sẵn toàn bộ `device_tasks` cho cả 4 Wave ngay lúc bấm `Start`?** | 1) Chốt cứng danh sách thiết bị mục tiêu (Snapshot) tại thời điểm bắt đầu, tránh thiết bị mới thêm vào group làm xáo trộn mẫu số %.<br>2) Kích hoạt ngay chốt chặn `Partial Unique Index` trên bảng `device_tasks`, ngăn chiến dịch khác vô tình chiếm thiết bị thuộc Wave 2, 3, 4 của chiến dịch này. |
| **Tại sao vẫn tạo task cho thiết bị đang `OFFLINE` nhưng lại gắn `deadlineAt` 24h?** | Thiết bị ONT nhà dân thường bị tắt nguồn ban ngày và bật lại buổi tối; tạo sẵn task giúp chúng tự nhận cập nhật ngay khi online lại. Ngược lại, `deadlineAt` 24h bảo đảm vài thiết bị hỏng nguồn/rút điện dài ngày không thể làm kẹt cứng cả chiến dịch ở trạng thái `RUNNING` mãi mãi. |

---

## PHẦN 2: MÁY TRẠNG THÁI CHIẾN DỊCH & ĐỢT CẬP NHẬT (SLIDE 8 - NỬA TRÁI)

### 2.1. Sơ đồ Máy trạng thái Chiến dịch (`CampaignStatus`)
*(File nguồn: [campaign_state_machine.drawio](file:///C:/Kist/diagrams/campaign_state_machine.drawio))*

```mermaid
stateDiagram-v2
    [*] --> DRAFT : [Operator] POST /api/campaigns
    DRAFT --> SCHEDULED : [Operator] Đặt lịch chạy (scheduledAt)
    SCHEDULED --> DRAFT : [Operator] Hủy lịch hẹn
    DRAFT --> RUNNING : [Operator] PATCH /start (Chạy ngay)
    SCHEDULED --> RUNNING : [System Scheduler] Đến giờ scheduledAt

    state RUNNING {
        [*] --> Wave_1
        Wave_1 --> Wave_2 : SuccessRate >= 95% + Soak Time
        Wave_2 --> Wave_3 : SuccessRate >= 95% + Soak Time
        Wave_3 --> Wave_4 : SuccessRate >= 95% + Soak Time
    }

    RUNNING --> PAUSED : [Auto-Pause Worker] FailureRate > Threshold\nHOẶC [Operator] PATCH /pause
    PAUSED --> RUNNING : [Operator] Khắc phục xong & PATCH /resume
    RUNNING --> COMPLETED : [Campaign Worker] Wave cuối đạt COMPLETED
    RUNNING --> ABORTED : [Operator] PATCH /abort (Hủy khẩn cấp)
    PAUSED --> ABORTED : [Operator] PATCH /abort (Quyết định dừng hẳn)
    COMPLETED --> [*]
    ABORTED --> [*]
```

* **Đồng bộ với `WaveStatus` (`PENDING | RUNNING | PAUSED | COMPLETED`):**
  * Quy ước nhóm **không dùng `WaveStatus = FAILED`**: Khi một Wave vượt ngưỡng lỗi hoặc không đạt `minSuccessRateToProceed` sau `deadlineAt`, cả Wave đang chạy và Campaign đều chuyển sang **`PAUSED`** để Operator điều tra (có thể quyết định `Resume` hoặc `Abort`).

### 2.2. Ma trận chuyển trạng thái, Tác nhân (Trigger) & Hệ quả lên Thiết bị

| Chuyển trạng thái | Tác nhân kích hoạt | Điều kiện hợp lệ (Guard) | Hành động hệ thống & Ảnh hưởng tới `device_tasks` |
| :--- | :--- | :--- | :--- |
| `[*] → DRAFT` | **Operator** | Firmware ở trạng thái `APPROVED` (đã duyệt 4-mắt). | Tạo `campaigns` + các dòng `campaign_waves` (`PENDING`); **chưa** tạo `device_tasks`. |
| `DRAFT → SCHEDULED` | **Operator** | `scheduledAt > now()`. | Lưu giờ hẹn; ghi `audit_logs`. |
| `SCHEDULED → DRAFT` | **Operator** | Chiến dịch chưa bắt đầu (`now < scheduledAt`). | Xóa `scheduledAt`, cho phép sửa lại cấu hình. |
| `DRAFT / SCHEDULED → RUNNING` | **Operator** hoặc **System Scheduler** | Giữ được `lock:group:{targetGroupId}`; không xung đột active task. | Lọc thiết bị, sinh `device_tasks (PENDING)`, mở Wave 1 (`RUNNING`), nạp Redis Semaphore. |
| `RUNNING → PAUSED` | **Auto-Pause Worker** hoặc **Operator** | `FailureRate > failureThresholdPercent` (với $N \ge 50$) hoặc lệnh tay. | Đổi Campaign & Wave hiện tại sang `PAUSED`. **Ngừng cấp task mới** (`check-in` trả `NO_TASK`); các máy đang `DOWNLOADING`/`INSTALLING`/`VERIFYING` vẫn chạy nốt để đảm bảo an toàn phần cứng. |
| `PAUSED → RUNNING` | **Operator** | Chỉ **Operator** mới có quyền `Resume` (không tự động resume). | Mở lại Campaign & Wave hiện tại sang `RUNNING`; tiếp tục cấp task cho các máy đang `PENDING`. |
| `RUNNING / PAUSED → ABORTED` | **Operator** | Chiến dịch chưa ở trạng thái kết thúc. | Trạng thái kết thúc cứng. Mọi `check-in` nhận `NO_TASK`; giải phóng toàn bộ slot Redis `sem:campaign:{id}`; chuyển hàng loạt các task `PENDING` chưa thực thi sang `FAILED` (`errorCode = 'CAMPAIGN_ABORTED'`, không retry) để giải phóng khóa `uq_active_device_task` cho chiến dịch khác (ví dụ Rollback Campaign). |
| `RUNNING → COMPLETED` | **Campaign Worker** | Wave cuối cùng đạt `COMPLETED`. | Ghi `finishedAt = now()`, giải phóng tài nguyên Redis, ghi `audit_logs`. |

*(Mọi gọi hàm chuyển trạng thái trái ma trận trên — ví dụ `Resume` một chiến dịch đã `ABORTED` hoặc `Start` lại chiến dịch `COMPLETED` — đều bị chặn và trả về HTTP **`409 Conflict`**.)*

---

## PHẦN 3: BỘ MÁY TỰ ĐỘNG TẠM DỪNG — AUTO-PAUSE ENGINE (SLIDE 9)

### 3.1. Công thức tính Tỷ lệ lỗi & Quy trình đánh giá
Background Worker chạy định kỳ **30 giây/lần**, đánh giá riêng trên **Wave đang `RUNNING`** theo công thức:

$$\text{FailureRate}_{\text{wave}} = \frac{\text{Count}(\text{FAILED}_{\text{final}}) + \text{Count}(\text{TIMEOUT}_{\text{final}}) + \text{Count}(\text{ROLLED\_BACK})}{\underbrace{\text{Count}(\text{SUCCESS}) + \text{Count}(\text{FAILED}_{\text{final}}) + \text{Count}(\text{TIMEOUT}_{\text{final}}) + \text{Count}(\text{ROLLED\_BACK}}}_{N \text{ (Tổng số task đã ở trạng thái kết thúc cuối cùng trong Wave)}}} \times 100\%$$

* **Điều kiện cần (Cold-Start Guard):** Chỉ đánh giá so sánh ngưỡng khi cỡ mẫu đã kết thúc đạt:
  $$N \ge \min\big(50,\; \lceil 0.5 \times \text{TotalTasksInWave} \rceil\big)$$
  *(Tức tối thiểu **50 thiết bị** đối với các Wave thông thường $\ge 100$ máy; hoặc tối thiểu **50% quy mô Wave** đối với các chiến dịch/nhóm nhỏ có dưới 100 máy.)*
* **Điều kiện đủ:** Nếu $\text{FailureRate}_{\text{wave}} > \text{failureThresholdPercent}$ (ví dụ cấu hình `5.0%`):
  1. Cập nhật nguyên tử `campaigns.status = 'PAUSED'` và `campaign_waves.status = 'PAUSED'` (`WHERE status = 'RUNNING'`).
  2. Ghi bản ghi bất biến vào `audit_logs` với `actorType = 'SYSTEM'`, `actorId = NULL`, `action = 'CAMPAIGN_AUTO_PAUSED'` kèm snapshot số liệu lỗi.
  3. Đẩy cảnh báo khẩn cấp qua WebSocket lên Dashboard và gửi Webhook/Email tới Operator.
  4. **Độc lập hoàn toàn với AI:** Bộ máy Auto-pause chạy bằng biểu thức toán học cơ học 100%; dù dịch vụ AI của Thành viên D bị chậm hay sập thì Auto-pause vẫn ngắt chiến dịch chính xác trong vòng $\le 30$ giây.

### 3.2. Giải trình chuyên sâu 4 câu hỏi cốt lõi về Auto-Pause

1. **Tại sao phải có cỡ mẫu tối thiểu $N \ge 50$ (Cold-Start Guard)?**
   * **Bản chất:** Đây không phải là tách một đợt test 50 máy riêng (việc chia đợt nhỏ đã có Wave 1 Canary 1% đảm nhiệm), mà là **vùng đệm thống kê (ngưỡng chờ an toàn)** bên trong mỗi Wave để chống **báo động giả (False Positive)** lúc mới mở đợt.
   * **Chứng minh bằng con số (giả sử ngưỡng cho phép `failureThresholdPercent = 5%`):**
     * Khi Wave vừa mở vài phút, số máy hoàn tất $N$ còn rất nhỏ. Nếu nhà dân tình cờ mất điện hoặc khách rút dây nguồn modem (lỗi ngoại cảnh, không phải lỗi firmware):
       * Tại $N = 2$, 2 máy mất điện $\Rightarrow 2/2 = \mathbf{100\%} > 5\%$ $\to$ Dừng oan!
       * Tại $N = 10$, chỉ **1 máy** mất điện $\Rightarrow 1/10 = \mathbf{10\%} > 5\%$ $\to$ Vẫn dừng oan!
       * Thậm chí tại $N = 19$, chỉ **1 máy** lỗi ngẫu nhiên $\Rightarrow 1/19 \approx \mathbf{5.26\%} > 5\%$ $\to$ Vẫn kích hoạt Auto-Pause oan!
     * **Tại mốc $N = 50$:** Để vượt ngưỡng $5\%$, phải có ít nhất **3 thiết bị lỗi hoàn toàn** ($3/50 = 6\% > 5\%$ — sau khi mỗi máy đã dùng hết 3 lượt retry hoặc bị Watchdog rollback). Xác suất 3 thiết bị độc lập cùng gặp sự cố ngẫu nhiên trong 50 máy đầu tiên là rất thấp; đồng thời con số 50 vẫn đủ nhỏ để nếu firmware hỏng thật (lỗi hàng loạt 30–100%), hệ thống phanh lại ngay khi mới ảnh hưởng vài chục máy, cứu toàn bộ hàng chục nghìn máy phía sau.

2. **Tại sao mẫu số là "số task ĐÃ KẾT THÚC trong Wave", không phải "tổng số máy của chiến dịch"?**
   * Giả sử chiến dịch có 50.000 máy, Wave 1 mở 500 máy, mới chạy xong 60 máy đầu tiên và **cả 60 máy đều bị brick/rollback**! Nếu lấy mẫu số là 50.000 thì tỷ lệ lỗi mới chỉ là $60 / 50.000 = 0.12\% < 5\%$ $\to$ hệ thống tưởng an toàn và tiếp tục đẩy firmware lỗi! Lấy mẫu số là $N$ (số máy đã ngã ngũ kết quả) mới phản ánh đúng xác suất lỗi thực tế ($60/60 = 100\%$).

3. **Tại sao đánh giá theo Wave hiện tại thay vì cộng dồn cả Campaign (Q3)?**
   * Giả sử Wave 1 (500 máy) và Wave 2 (4.500 máy) chạy thành công 100% (5.000 máy `SUCCESS`), nhưng sang Wave 3 (mở ở một khu vực có lô phần cứng khác), 200 máy đầu tiên hoàn tất đều bị `ROLLED_BACK`! Nếu tính cộng dồn toàn Campaign thì tỷ lệ lỗi là $200 / 5.200 = 3.84\% < 5\%$ (bị 5.000 máy thành công trước đó "pha loãng"), làm chậm trễ việc dừng khẩn cấp. Tính riêng trên Wave đang chạy cho kết quả $200/200 = 100\%$ và ngắt ngay lập tức.

4. **Tại sao không đếm các lần lỗi đang chờ Retry vào `FailureRate` (Q4)?**
   * Mạng Internet hộ gia đình chập chờn làm đứt kết nối tải file ở lần thử đầu là chuyện bình thường. Nhờ cơ chế retry tối đa 3 lần (backoff 1' → 5' → 15'), các lỗi mạng thoáng qua sẽ tự phục hồi thành `SUCCESS`. Chỉ khi task rơi vào `ROLLED_BACK` hoặc hết sạch 3 lượt vẫn `FAILED`/`TIMEOUT` thì mới thực sự là ca cập nhật thất bại cần đưa vào `FailureRate`.

---

## PHẦN 4: XỬ LÝ ĐỒNG THỜI & KIỂM SOÁT TẢI TẢI XUỐNG (SLIDE 7 & SLIDE 9)

### 4.1. Chống xung đột khi 2 Operator cùng Start 2 chiến dịch chung thiết bị (Mục 9)
Áp dụng kiến trúc **Bảo vệ 2 lớp (Defense-in-Depth)** để bảo đảm bất biến: *"Tại mọi thời điểm, 1 thiết bị chỉ có tối đa 1 task đang hoạt động"*:

1. **Lớp 1 — Tầng Ứng dụng: Redis Distributed Lock (`SET lock:group:{targetGroupId} <token> NX PX 30000`)**
   * Mỗi thiết bị chỉ thuộc duy nhất 1 `device_groups`. Khi Operator A và Operator B bấm `Start` cùng lúc cho 2 chiến dịch nhắm vào cùng `targetGroupId`, chỉ 1 request lấy được lock trên Redis và tiến hành sinh `device_tasks`.
   * Request còn lại chờ hoặc nhận ngay **`409 Conflict`** kèm danh sách/số lượng thiết bị đang nằm trong chiến dịch đang chạy.
2. **Lớp 2 — Tầng Cơ sở dữ liệu: Partial Unique Index (Chốt chặn cuối cùng - Last Line of Defense)**
   * Đồng bộ chính xác với schema SQL trong code prototype ([db.py](file:///C:/Kist/prototype/device_agent/db.py#L108-L110)):
     ```sql
     CREATE UNIQUE INDEX ux_device_tasks_one_active_per_device
     ON device_tasks (deviceId)
     WHERE status IN ('PENDING', 'DOWNLOADING', 'INSTALLING', 'VERIFYING');
     ```
   * **Lý do cần cả 2 lớp:** Redis Lock giúp kiểm tra nhanh, trả thông báo lỗi thân thiện và tránh tạo transaction lớn vô ích trên DB; nhưng trong hệ thống phân tán, lock vẫn có rủi ro cực nhỏ bị hết TTL do GC pause hoặc lệch mạng. Partial Unique Index của PostgreSQL bảo đảm **tuyệt đối 100% tính toàn vẹn dữ liệu** ở mức ACID, trong khi vẫn cho phép một thiết bị có nhiều dòng lịch sử `SUCCESS`/`FAILED` của các chiến dịch quá khứ.

### 4.2. Kiểm soát tải tải xuống `maxConcurrentDevices` (Mục 10 & Quy ước Q6)
* **Bài toán:** Nếu 5.000–25.000 thiết bị cùng tải file 50 MB đồng thời, băng thông Egress lên tới hàng trăm Gbps gây nghẽn mạng ISP và Storage.
* **Giải pháp — Redis Semaphore theo từng chiến dịch (`sem:campaign:{id}`):**
  1. **Cấp slot (Acquire):** Khi thiết bị `check-in` có task `PENDING` hợp lệ, API gọi Lua script nguyên tử trên Redis kiểm tra `current_downloads < maxConcurrentDevices`.
     * Đạt: Tăng bộ đếm (hoặc giữ lease có TTL = 15 phút bằng đúng timeout `DOWNLOADING`), chuyển task sang `DOWNLOADING` và cấp Pre-signed URL.
     * Hết slot: Không đổi trạng thái task, trả về `{ "action": "NO_TASK", "nextCheckInSeconds": 300 }` để thiết bị tự quay lại sau ~5 phút ± 30s Jitter.
  2. **Trả slot (Release — đúng quy ước Q6):** Giải phóng slot **ngay khi thiết bị báo đã tải xong** (`stage = DOWNLOADED` / `INSTALLING` $\to$ task chuyển sang `INSTALLING`), hoặc khi gặp `FAILED` / `TIMEOUT` ở bước `DOWNLOADING`. Không giữ slot trong lúc thiết bị flash ROM và reboot vì lúc đó thiết bị không còn tiêu tốn băng thông mạng!
  3. **Chống rò slot (Slot Leak) & Cơ chế Fallback khi Redis sập:**
     * Nếu thiết bị rút điện lúc đang tải, Worker quét timeout sau **15 phút** sẽ chuyển `DOWNLOADING → TIMEOUT/PENDING` và thu hồi lại slot trên Redis.
     * **Fallback an toàn:** Nếu Redis Cluster mất kết nối, hệ thống tự động chuyển sang đếm trực tiếp trên DB:
       ```sql
       SELECT COUNT(*) FROM device_tasks WHERE campaignId = $1 AND status = 'DOWNLOADING';
       ```
       Nhờ có sẵn Composite Index `ix_device_tasks_campaign_status(campaignId, status)`, truy vấn Index-Only Scan vẫn chạy nhanh và giữ vững trần `maxConcurrentDevices`.

### 4.3. Dòng bổ sung vào Bảng tình huống lỗi (Slide 9 — Ghép cùng Thành viên B)
*(Đúng cấu trúc 3 cột mà Thành viên B chủ trì trên Slide 9)*:

| Tình huống lỗi | Chuyện gì xảy ra? | Hệ thống phát hiện thế nào? | Khôi phục / Ngăn chặn ra sao? |
| :--- | :--- | :--- | :--- |
| **Xung đột 2 chiến dịch chung thiết bị** | Hai Operator đồng thời bấm `Start` 2 chiến dịch nhắm vào cùng một nhóm thiết bị (hoặc bấm đúp 2 lần). | **Lớp 1:** Redis Distributed Lock `lock:group:{targetGroupId}` phát hiện khóa đang bận.<br>**Lớp 2:** Truy vấn kiểm tra active task & chốt chặn `Partial Unique Index` ở DB từ chối ghi trùng. | Giữ nguyên chiến dịch đầu tiên chạy bình thường; trả `409 Conflict` ngay cho thao tác thứ hai mà không tạo bất kỳ bản ghi `device_tasks` rác nào. |
| **Tỷ lệ lỗi đợt cập nhật tăng vọt** | Firmware mới gặp lỗi tương thích trên một lô phần cứng thực tế khiến nhiều máy `ROLLED_BACK` / `FAILED` hết lượt. | **Campaign Worker** quét mỗi 30s trên Wave hiện tại phát hiện `FailureRate > failureThresholdPercent` sau khi đủ cỡ mẫu $N \ge 50$. | Tự động chuyển Campaign & Wave sang `PAUSED` (ngừng giao task mới), ghi `audit_logs (SYSTEM)` và bắn cảnh báo khẩn cho Operator kiểm tra. |

---

## PHẦN 5: KHẢ NĂNG QUAN SÁT (#11) & KHUNG GIỜ BẢO TRÌ ĐA MÚI GIỜ (ĐIỂM CỘNG #14)

### 5.1. Khả năng quan sát hệ thống — Observability (Yêu cầu Mở rộng #11)
Trên giao diện **Campaign Live Dashboard** (lấy dữ liệu qua `GET /api/campaigns/{id}/progress`), Operator giám sát trực quan 4 nhóm thông tin thời gian thực:
1. **Tiến độ từng Wave & Thời gian:** Trạng thái từng đợt (`1% → 10% → 50% → 100%`), đồng hồ đếm ngược **Soak Time** còn lại trước khi mở đợt mới, thời gian còn lại tới hạn chót `deadlineAt` của Wave và tỷ lệ thiết bị đang `OFFLINE` chưa nhận task.
2. **Phễu trạng thái Task trực tiếp:** Số lượng thiết bị ở từng bước `PENDING`, `DOWNLOADING`, `INSTALLING`, `VERIFYING`, `SUCCESS`, `FAILED`, `TIMEOUT`, `ROLLED_BACK`.
3. **Mức sử dụng Slot tải & Băng thông:** Thanh đo `activeDownloads / maxConcurrentDevices` (ví dụ `482 / 500 slots`) và thời gian hoàn tất cập nhật trung bình/thiết bị.
4. **Sức khỏe chiến dịch & Phân tích lỗi:** Hiển thị song song **`FailureRate` của Wave hiện tại** (dùng cho Auto-pause) và **`FailureRate` cộng dồn toàn Campaign**, kèm bảng **Top 5 `errorCode`** xuất hiện nhiều nhất và khung gợi ý nguyên nhân gốc từ AI (nếu khả dụng).

* **4 Tín hiệu cảnh báo đỏ (Red Flags) báo hiệu Operator cần can thiệp/dừng ngay cả khi chưa chạm ngưỡng Auto-pause:**
  * `ROLLED_BACK > 0` xuất hiện liên tiếp (dấu hiệu Watchdog phần cứng phải cứu máy khỏi boot-loop — lỗi nghiêm trọng hơn lỗi mạng tải file).
  * `TIMEOUT` tăng đột biến tập trung ở trạng thái `VERIFYING` (thiết bị reboot xong mất kết nối WAN không quay lại được).
  * Một mã lỗi duy nhất (ví dụ `ERR_WATCHDOG_BOOT_TIMEOUT` hoặc `ERR_CHECKSUM_MISMATCH`) chiếm đa số áp đảo (> 70% tổng số ca lỗi).
  * `FailureRate` của Wave tăng dốc liên tục qua từng chu kỳ 30s tiến sát `failureThresholdPercent`.

### 5.2. Điểm cộng #14 — Khung giờ bảo trì theo từng khách hàng & Đa múi giờ
* **Mô hình dữ liệu (đã đồng nhất tên cột với ERD chung và `db.py` của Thành viên B):**
  * Bảng `device_groups` có 2 trường:
    * `timezone`: Chuẩn IANA Time Zone Database (ví dụ: `"Asia/Ho_Chi_Minh"`, `"Asia/Seoul"`, `"Europe/Berlin"`).
    * `maintenanceWindow`: Chuỗi khung giờ địa phương dạng `"HH:MM-HH:MM"` (ví dụ: `"01:00-05:00"`, hỗ trợ cả khung vắt qua nửa đêm như `"23:00-04:00"`). Nếu `NULL` $\to$ cho phép cập nhật 24/7.
* **Logic kiểm tra ngay tại API `POST /api/device-agent/check-in`:**
  1. Quy đổi thời gian chuẩn `UTC now` của server sang giờ địa phương theo `device_group.timezone` của thiết bị.
  2. Nếu giờ hiện tại **nằm ngoài `maintenanceWindow`** (và chiến dịch không mang cờ khẩn cấp `bypassMaintenanceWindow = true` — đồng bộ với Emergency Rollback §3.5):
     * Server trả ngay `{ "action": "NO_TASK", "nextCheckInSeconds": 300 }` (không xin slot Redis, không đổi trạng thái task).
  3. Nếu **nằm trong `maintenanceWindow`**: Tiếp tục luồng kiểm tra điều kiện tương thích và xin slot tải bình thường.
  4. **Tính `deadlineAt` thông minh:** Thời hạn `deadlineAt` của Wave được cộng bù khoảng thời gian chờ ngoài khung bảo trì (đảm bảo tối thiểu đủ ít nhất 1 khung giờ bảo trì trọn vẹn $\ge 24\text{h}$ đồng hồ thực) để không đánh `TIMEOUT` oan các task `PENDING` đang đợi đến nửa đêm.
* **Lập luận Tại sao kiểm tra lúc Check-in thay vì lập lịch Cron Push theo từng múi giờ?**
  * Với 30 khách hàng ISP ở nhiều quốc gia/múi giờ (có nơi áp dụng đổi giờ mùa hè DST), việc quản lý hàng chục bộ lập lịch Push rất phức tạp và dễ lệch giờ. Kiểm tra ngay lúc thiết bị `check-in` bằng thư viện IANA trên server giữ cho **Device Agent hoàn toàn stateless** (thiết bị không cần biết múi giờ hay cấu hình lại khi ISP đổi lịch bảo trì từ `01:00-05:00` sang `02:00-04:00`).

---

## PHẦN 6: ĐẶC TẢ API QUẢN LÝ CHIẾN DỊCH — BÀN GIAO CHO THÀNH VIÊN B (SLIDE 12)

> Phần này cung cấp đầy đủ đặc tả endpoint bắt buộc **`POST /api/campaigns` `(*)`** và nhóm API điều khiển chiến dịch theo chuẩn envelope `{ "status", "message", "data" }` để Thành viên B ghép trực tiếp vào **Slide 12 (Phác thảo API)**.

### 6.1. Danh sách Endpoint thuộc phân hệ Campaign Management

| Method & Path | Quyền RBAC (JWT — khớp Slide 11) | Mô tả chức năng |
| :--- | :--- | :--- |
| **`POST /api/campaigns` `(*)`** | `OPERATOR` *(ADMIN chỉ break-glass có audit)* | Tạo chiến dịch mới ở trạng thái `DRAFT` / `SCHEDULED` kèm cấu hình các đợt `campaign_waves`. |
| `GET /api/campaigns/{id}/progress` | `OPERATOR`, `QA`, `ADMIN` | Thống kê tiến độ real-time theo từng Wave và cộng dồn cho Dashboard. |
| `GET /api/campaigns/{id}/tasks` | `OPERATOR`, `QA`, `ADMIN` | Kết quả chi tiết từng thiết bị (phân trang / lọc theo trạng thái `status`, `errorCode`). |
| `PATCH /api/campaigns/{id}/start` | `OPERATOR` *(ADMIN break-glass)* | Khóa group, lọc thiết bị, sinh `device_tasks` và bắt đầu chạy Wave 1 (`RUNNING`). |
| `PATCH /api/campaigns/{id}/pause` | `OPERATOR` *(ADMIN break-glass)* | Tạm dừng thủ công chiến dịch đang `RUNNING` sang `PAUSED`. |
| `PATCH /api/campaigns/{id}/resume` | `OPERATOR` *(ADMIN break-glass)* | Tiếp tục chạy chiến dịch đang `PAUSED` sang `RUNNING`. |
| `PATCH /api/campaigns/{id}/abort` | `OPERATOR` *(ADMIN break-glass)* | Hủy khẩn cấp chiến dịch (`RUNNING/PAUSED → ABORTED`), thu hồi slot tải & giải phóng task `PENDING`. |

### 6.2. Chi tiết Endpoint bắt buộc `(*)`: `POST /api/campaigns`

* **Xác thực & Phân quyền:** Header `Authorization: Bearer <JWT_TOKEN>` — yêu cầu vai trò **`OPERATOR`** *(theo nguyên tắc tách nhiệm vụ trên Slide 11, `ADMIN` không vận hành chiến dịch thường ngày trừ chế độ khẩn cấp break-glass bắt buộc ghi `audit_logs`; khác hoàn toàn với HMAC + Nonce của endpoint thiết bị vì đây là thao tác quản trị của con người gắn với `createdBy`)*.
* **Request Body (`application/json`):**
  ```json
  {
    "name": "Rollout v2.4.1 - ISP Alpha Hanoi",
    "firmwareId": "7f3c9a12-4b10-4e8e-9c1a-2b5f8d901234",
    "targetGroupId": "3a8d1b20-91e4-4c77-8012-9f4a1c3d5678",
    "failureThresholdPercent": 5.0,
    "maxConcurrentDevices": 500,
    "scheduledAt": "2026-11-25T18:00:00Z",
    "waves": [
      { "waveOrder": 1, "rolloutPercentage": 1.0,   "minSuccessRateToProceed": 95.0, "soakMinutes": 120 },
      { "waveOrder": 2, "rolloutPercentage": 10.0,  "minSuccessRateToProceed": 95.0, "soakMinutes": 120 },
      { "waveOrder": 3, "rolloutPercentage": 50.0,  "minSuccessRateToProceed": 95.0, "soakMinutes": 0   },
      { "waveOrder": 4, "rolloutPercentage": 100.0, "minSuccessRateToProceed": 95.0, "soakMinutes": 0   }
    ]
  }
  ```
* **Quy tắc kiểm tra hợp lệ (Server-side Validation):**
  1. `firmwareId` phải tồn tại và có **`status == "APPROVED"`** (firmware mới `UPLOADED` chưa qua QA duyệt 4-mắt hoặc đã `DEPRECATED` đều bị từ chối).
  2. Trong `targetGroupId` phải có ít nhất 1 thiết bị có cùng `model` với bản firmware được chọn.
  3. Danh sách `waves` không rỗng, `rolloutPercentage` phải **tăng nghiêm ngặt** theo `waveOrder` trong khoảng `(0, 100]` và đợt cuối cùng phải đạt `100.0`.
  4. `0 < failureThresholdPercent <= 100`, `maxConcurrentDevices >= 1`; nếu có `scheduledAt` thì phải ở tương lai (`> now()`).
* **Response `201 Created`:**
  ```json
  {
    "status": 201,
    "message": "Tạo chiến dịch cập nhật thành công",
    "data": {
      "campaignId": "c19e4b88-0a22-4f9b-b123-8899aabbccdd",
      "name": "Rollout v2.4.1 - ISP Alpha Hanoi",
      "status": "SCHEDULED",
      "firmwareVersion": "2.4.1",
      "targetModel": "DASAN-H660GM",
      "failureThresholdPercent": 5.0,
      "maxConcurrentDevices": 500,
      "scheduledAt": "2026-11-25T18:00:00Z",
      "waves": [
        { "waveId": "w1-...", "waveOrder": 1, "rolloutPercentage": 1.0,   "status": "PENDING" },
        { "waveId": "w2-...", "waveOrder": 2, "rolloutPercentage": 10.0,  "status": "PENDING" },
        { "waveId": "w3-...", "waveOrder": 3, "rolloutPercentage": 50.0,  "status": "PENDING" },
        { "waveId": "w4-...", "waveOrder": 4, "rolloutPercentage": 100.0, "status": "PENDING" }
      ],
      "createdBy": "operator@dasan.local",
      "createdAt": "2026-11-24T08:30:00Z"
    }
  }
  ```
  *(Nếu `scheduledAt == null`, chiến dịch tạo ra có `"status": "DRAFT"`.)*
* **Bảng mã trạng thái HTTP (Status Codes):**

  | HTTP Code | Ý nghĩa & Tình huống trả về |
  | :-: | :--- |
  | **`201 Created`** | Tạo mới thành công `campaigns` và `campaign_waves` trong 1 DB Transaction, ghi `audit_logs`. |
  | **`400 Bad Request`** | Sai định dạng dữ liệu: `waves` không tăng dần đến 100%, `maxConcurrentDevices <= 0`, `scheduledAt` ở quá khứ. |
  | **`401 Unauthorized`** | Thiếu JWT token hoặc token đã hết hạn / chữ ký không hợp lệ. |
  | **`403 Forbidden`** | Người gọi có vai trò `DEVELOPER` hoặc `QA` (không có quyền tạo/vận hành chiến dịch). |
  | **`404 Not Found`** | `firmwareId` hoặc `targetGroupId` không tồn tại. |
  | **`409 Conflict`** | Firmware chưa ở trạng thái `APPROVED` (ví dụ đang `UPLOADED` hoặc `DEPRECATED`), hoặc nhóm đích không có thiết bị nào khớp `model`. |

---

## PHẦN 7: CHỐT KHỚP NỐI LIÊN THÀNH VIÊN (CROSS-REVIEW VỚI A, B, D)

Để bảo đảm 16 slide và các sơ đồ của cả nhóm khớp tuyệt đối không mâu thuẫn (giải quyết dứt điểm các điểm mở tại mục 7.2 của [DEVICE_AGENT_DESIGN.md](file:///C:/Kist/docs/member-b/DEVICE_AGENT_DESIGN.md#L262-L272)):

| Điểm giao tiếp | Đối tác | Quyết định thống nhất |
| :--- | :---: | :--- |
| **1. Báo tải xong & Trả slot tải (Q5, Q6)** | **B** | Thiết bị gửi `POST /tasks/{id}/result` với `stage = DOWNLOADED` (hoặc `INSTALLING` ngay sau `DOWNLOADING`) đều chuyển task sang `INSTALLING` và **giải phóng ngay 1 slot** `sem:campaign:{id}`. |
| **2. Tách bạch trách nhiệm 2 Background Worker** | **B** | • **Device Task Sweeper (phần B):** Quét `lastHeartbeatAt` (15'/10'/5') để đánh dấu `TIMEOUT`/retry và quét `wave.deadlineAt` cho task `PENDING`.<br>• **Campaign Worker (phần C):** Chỉ **đọc** số liệu trạng thái cuối từ DB để tính `FailureRate` (Auto-pause) và `SuccessRate` (Promotion Gate / hoàn tất Wave). Hai worker không bao giờ tranh chấp ghi đè cùng 1 dòng `device_tasks`. |
| **3. Tên cột Khung giờ bảo trì (#14)** | **A, B** | Thống nhất dùng `device_groups.timezone` (`TEXT`) + `device_groups.maintenanceWindow` (`TEXT`, ví dụ `"01:00-05:00"`) khớp 100% với ERD chung và [db.py](file:///C:/Kist/prototype/device_agent/db.py#L23-L24) của B. |
| **4. Xử lý task `PENDING` khi Campaign `ABORTED`** | **A, B** | Khi Campaign chuyển sang `ABORTED`, các thiết bị đang dở `DOWNLOADING/INSTALLING/VERIFYING` chạy nốt an toàn; toàn bộ task `PENDING` chưa từng bắt đầu được chuyển hàng loạt sang **`FAILED` với `errorCode = 'CAMPAIGN_ABORTED'`** (`finishedAt = NOW()`, không retry) nhằm giải phóng ngay `Partial Unique Index` (`uq_active_device_task`) mà không cần thêm giá trị enum ngoài đề bài. |
| **5. Ranh giới giữa Auto-Pause và AI / Rollback** | **D** | Auto-pause của C là **luật cơ học độc lập** (chuyển sang `PAUSED` trong $\le 30\text{s}$); AI của D chỉ đọc mẫu lỗi để hiển thị khuyến nghị cho Operator. Nếu lỗi mới bộc phát sau khi chiến dịch đã `COMPLETED`, hệ thống dùng cơ chế **Rollback Campaign** của D dựa trên `device_firmware_histories`. |

---

## PHẦN 8: BULLET POINTS LÊN SLIDE, KỊCH BẢN THUYẾT TRÌNH (2.5 PHÚT) & BỘ Q&A PHẢN BIỆN

### 8.1. Nội dung cô đọng đặt lên từng Slide (Copy-paste trực tiếp vào PPT)

#### 📌 Slide 7: Luồng 2 — Triển khai chiến dịch, Canary Waves & Kiểm soát tải
* **Chia đợt cộng dồn (Canary Rollout):** `1% → 10% → 50% → 100%` (kích thước đợt: `1% / 9% / 40% / 50%`), sinh sẵn `device_tasks (PENDING)` khi Start để chốt snapshot mục tiêu.
* **Chọn thiết bị Wave 1 (1%) có chủ đích:** Ưu tiên thiết bị Lab/nội bộ ISP, phủ đủ các đời phần cứng (*Hardware Revisions*), **loại trừ tuyệt đối VIP** (bệnh viện, ngân hàng, Leased Line).
* **Promotion Gate (Cổng thăng hạng đợt):** Chỉ mở Wave kế tiếp khi đạt **`SuccessRate ≥ 95%`** + vượt qua **Soak Time (2–4h)** để bắt lỗi ngầm (memory leak, rớt PPPoE).
* **Kiểm soát tải & Khung bảo trì:** Giới hạn lượt tải đồng thời qua **Redis Semaphore `sem:campaign:{id}`** (`maxConcurrentDevices`, cấp khi `DOWNLOADING`, trả ngay khi tải xong `INSTALLING`); kiểm tra `timezone` + `maintenanceWindow` ngay lúc `check-in`.

#### 📌 Slide 8 (Nửa trái): Máy trạng thái Chiến dịch (Campaign Lifecycle)
* **6 trạng thái tách bạch với Device Task:** `DRAFT ↔ SCHEDULED → RUNNING ↔ PAUSED → COMPLETED / ABORTED`.
* **Phân định rõ Trigger:** Operator chủ động (`Start`, `Pause`, `Resume`, `Abort`, hủy lịch) vs. Hệ thống tự động (`Scheduler` mở theo giờ hẹn, `Auto-Pause Worker` phanh khi vượt ngưỡng lỗi, `Campaign Worker` chốt hoàn tất).
* **Chống treo vô hạn (Q7):** Mỗi Wave có hạn chót `deadlineAt` (mặc định 24h) — thiết bị `OFFLINE` dài ngày chuyển sang `TIMEOUT`, không làm kẹt chiến dịch.

#### 📌 Slide 9 (Phần của C ghép với B): Auto-Pause, Đồng thời & Observability
* **Auto-Pause cơ học (30s/lần, độc lập AI):** Tính `FailureRate` trên **số task đã kết thúc cuối cùng trong Wave hiện tại** (không tính task đang retry), kèm **Cold-Start Guard ($N \ge 50$)** chống báo động giả lúc mới mở đợt.
* **Chống xung đột 2 chiến dịch (Defense-in-Depth):** **Redis Distributed Lock** (`lock:group:{targetGroupId}`) ở tầng API + **Partial Unique Index** ở tầng DB (1 thiết bị tối đa 1 active task).
* **Observability Dashboard (#11):** Theo dõi song song lỗi theo Wave & cộng dồn, mức dùng slot tải, countdown Soak Time / `deadlineAt`, Top `errorCode` và cảnh báo đỏ khi `ROLLED_BACK` xuất hiện.

---

### 8.2. Kịch bản nói bấm giờ chuẩn (~2 phút 30 giây cho Thành viên C)

> **🎤 Slide 7 (~1 phút):**
> *"Tiếp nối cơ chế check-in phía thiết bị của bạn B, em xin trình bày bộ máy điều phối chiến dịch. Khi Operator bấm Start, chúng em không đẩy firmware ồ ạt cho 50.000 máy cùng lúc mà chia thành 4 đợt cộng dồn: 1% → 10% → 50% → 100%. Đặc biệt ở đợt Canary 1%, thiết bị không chọn ngẫu nhiên mà ưu tiên máy nội bộ ISP, đại diện đủ các lô phần cứng và loại trừ tuyệt đối khách hàng VIP như bệnh viện, ngân hàng. Giữa các đợt đầu bắt buộc có thời gian ngâm Soak Time từ 2 đến 4 giờ cùng điều kiện thành công từ 95% trở lên để bắt các lỗi âm ỉ như memory leak. Đồng thời, tại mỗi lần check-in, hệ thống đối chiếu khung giờ bảo trì theo múi giờ từng ISP và dùng Redis Semaphore giới hạn đúng `maxConcurrentDevices` thiết bị tải file cùng lúc, trả lại slot ngay khi máy tải xong để bảo vệ băng thông."*
>
> **🎤 Slide 8 — nửa trái (~30 giây):**
> *"Về vòng đời vĩ mô, chiến dịch vận hành qua máy trạng thái 6 bước từ `DRAFT`, `SCHEDULED`, `RUNNING`, `PAUSED` đến `COMPLETED` hoặc `ABORTED`, tách rõ thao tác của Operator và Worker tự động. Để tránh vài thiết bị nhà dân tắt nguồn dài ngày làm treo cả chiến dịch, mỗi đợt đều có hạn chót `deadlineAt` 24 giờ để chốt trạng thái hoàn tất đúng hạn."*
>
> **🎤 Slide 9 — khối Auto-Pause, Đồng thời & Dashboard (~1 phút):**
> *"Về lưới an toàn vận hành, Auto-Pause Worker quét mỗi 30 giây tính tỷ lệ lỗi trên các thiết bị đã ngã ngũ kết quả cuối cùng trong Wave hiện tại — không tính các máy đang chờ retry — và áp dụng ngưỡng cỡ mẫu tối thiểu 50 máy để không dừng oan chiến dịch chỉ vì 1–2 hộ dân mất điện lúc đầu. Luật này chạy cơ học độc lập hoàn toàn với AI. Trên Dashboard, Operator giám sát trực tiếp tốc độ tiêu thụ slot tải, top mã lỗi và tỷ lệ `ROLLED_BACK` để can thiệp sớm. Cuối cùng, để chặn tuyệt đối việc 2 Operator vô tình chạy đè 2 chiến dịch lên cùng thiết bị, nhóm kết hợp 2 lớp bảo vệ: Redis Distributed Lock theo nhóm ở tầng API và Partial Unique Index ngay dưới tầng Database."*

---

### 8.3. Bộ 7 câu hỏi phản biện (Q&A) & Câu trả lời chuẩn bị sẵn

1. **Hỏi:** *“Nếu chiến dịch đang chạy bị Auto-pause (hoặc Operator bấm Pause), những thiết bị đang tải dở hoặc đang flash firmware có bị dừng ngay lập tức không?”*
   * **Trả lời:** **Không dừng ngang.** Các thiết bị đã ở trạng thái `DOWNLOADING`, `INSTALLING` hoặc `VERIFYING` vẫn được hoàn tất quy trình và gửi kết quả về bình thường; trạng thái `PAUSED` chỉ khóa việc cấp task mới (`check-in` trả `NO_TASK` cho các máy đang `PENDING`). Cắt ngang lúc thiết bị đang tải/flash vừa gây lãng phí băng thông đã tải, vừa tiềm ẩn rủi ro mất an toàn thiết bị, trong khi để chúng chạy nốt còn giúp thu thập thêm log thực tế phục vụ điều tra nguyên nhân lỗi.

2. **Hỏi:** *“Làm sao đảm bảo thiết bị của khách hàng VIP (bệnh viện, ngân hàng) không bị bốc nhầm vào đợt Canary 1% thử nghiệm?”*
   * **Trả lời:** Ngay từ mô hình phân nhóm (`device_groups`) hoặc gắn nhãn thiết bị, các đường truyền trọng yếu/Leased Line được tách nhóm riêng hoặc gắn thuộc tính ưu tiên SLA cao. Thuật toán phân bổ Wave khi bấm `Start` áp bộ lọc cứng: loại trừ nhóm VIP khỏi tập ứng viên của Wave 1 và Wave 2, chỉ xếp chúng vào Wave cuối (Wave 4 — 100%) sau khi bản firmware đã vượt qua tối thiểu 2 đợt ngâm Soak Time thực tế và chỉ thực thi đúng trong `maintenanceWindow` ban đêm của khách hàng đó.

3. **Hỏi:** *“Tại sao Auto-Pause phải chờ cỡ mẫu tối thiểu $N \ge 50$? Nhỡ Wave chỉ có 20 thiết bị thì sao?”*
   * **Trả lời:** Với ngưỡng lỗi 5%, nếu không có $N \ge 50$, chỉ cần 1 hộ gia đình tình cờ mất điện trong 19 máy đầu tiên ($1/19 = 5.26\%$) là cả chiến dịch 50.000 máy đã bị báo động giả và dừng oan. Ở mốc $N = 50$, cần tối thiểu 3 máy lỗi thực sự (sau khi đã hết 3 lượt retry) mới vượt 5%, giúp lọc nhiễu ngẫu nhiên rất hiệu quả mà vẫn phanh kịp ngay ở vài chục máy đầu nếu firmware lỗi thật. Với các nhóm nhỏ có tổng quy mô Wave dưới 100 máy, công thức tự động hạ điều kiện xuống $\min(50, 50\% \text{ tổng số task của Wave})$ — ví dụ Wave 20 máy thì đánh giá ngay từ máy thứ 10.

4. **Hỏi:** *“Nếu cụm Redis bị sập giữa chừng thì giới hạn `maxConcurrentDevices` và chống xung đột 2 chiến dịch có bị gãy không?”*
   * **Trả lời:** **Không bị gãy** nhờ thiết kế Defense-in-Depth:
     * Về chống xung đột 2 chiến dịch: Dưới PostgreSQL luôn có chốt chặn cứng `Partial Unique Index` trên `device_tasks(deviceId)` cho các trạng thái active — DB sẽ từ chối ngay mọi lệnh insert trùng dù không có Redis Lock.
     * Về giới hạn tải `maxConcurrentDevices`: Khi Redis timeout, API tự động fallback sang đếm trực tiếp số dòng `status = 'DOWNLOADING'` theo `campaignId` trên PostgreSQL thông qua Composite Index `(campaignId, status)`. Thông lượng có thể giảm nhẹ so với in-memory Redis nhưng trần băng thông mạng vẫn được bảo vệ tuyệt đối.

5. **Hỏi:** *“Nếu một thiết bị nhận slot tải (`DOWNLOADING`) rồi bị mất điện vĩnh viễn không bao giờ gửi báo cáo lại, slot tải đó có bị kẹt mất luôn không?”*
   * **Trả lời:** Không bị kẹt. Mỗi slot tải cấp cho trạng thái `DOWNLOADING` gắn liền với hạn timeout **15 phút** (bằng đúng thời hạn của Pre-signed URL). Khi thiết bị im lặng quá 15 phút tính từ `lastHeartbeatAt`, Background Sweeper chuyển trạng thái task rời khỏi `DOWNLOADING` (về `PENDING` chờ retry hoặc `TIMEOUT` cuối) và giải phóng ngay slot đó cho thiết bị khác.

6. **Hỏi:** *“Tại sao lại tách riêng `FailureRate` theo Wave để Auto-pause mà không tính trên toàn bộ chiến dịch?”*
   * **Trả lời:** Để chống hiệu ứng **"pha loãng thống kê" (Metric Dilution)**. Nếu Wave 1 và Wave 2 đã thành công 5.000 máy, sang Wave 3 gặp một lô phần cứng không tương thích làm hỏng liên tiếp 200 máy đầu tiên: tính gộp toàn chiến dịch chỉ ra $200/5.200 = 3.8\%$ (chưa vượt ngưỡng 5%, hệ thống không dừng!), nhưng tính riêng trên Wave 3 sẽ ra $200/200 = 100\%$ và ngắt cầu dao ngay lập tức.

7. **Hỏi:** *“Nếu chiến dịch đã chạy xong `COMPLETED` cả 4 Wave rồi hôm sau mới phát hiện lỗi ngầm cần quay về bản cũ thì xử lý thế nào?”*
   * **Trả lời:** Khi chiến dịch đã `COMPLETED`, hệ thống không sửa ngược trạng thái cũ để giữ tính toàn vẹn lịch sử kiểm toán, mà kích hoạt tính năng **Emergency Rollback Campaign** (phối hợp cùng phần thiết kế của Thành viên D): Hệ thống tra cứu bảng `device_firmware_histories` để tạo tự động một chiến dịch mới đưa các thiết bị bị ảnh hưởng quay về phiên bản ổn định liền trước một cách có kiểm soát (vẫn qua giới hạn tải `maxConcurrentDevices` để không sập mạng).
