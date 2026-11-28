# ĐẶC TẢ TỔNG HỢP REST API & NGUYÊN TẮC RESTFUL
## Bước 3 & Nội dung Slide 12 · Nền tảng triển khai cập nhật Firmware (DASAN Vietnam)

| | |
| :--- | :--- |
| **Phụ trách chính** | Thành viên B *(chủ trì Slide 12 & 2 endpoint thiết bị)* · Phối hợp Thành viên C *(`POST /api/campaigns`)* & Thành viên D *(RBAC, Auth, Audit)* |
| **Nguồn đề bài** | `KITS2026_OJT2_Assignments.pdf` — Bước 3: API Outline (trang 4–5/15), Slide 12 (trang 7/15) |
| **Định dạng phản hồi chuẩn** | `{ "status": <HTTP_CODE>, "message": "<string>", "data": { ... } }` trên 100% endpoint |
| **Checklist đáp ứng** | `docs/checklists/system-design-gate.md` — **CHK010, CHK030, CHK031, CHK032** |

---

## 1. DANH SÁCH ĐẦY ĐỦ 14 NHÓM ENDPOINT BƯỚC 3 (17 THAO TÁC)

| # | Phương thức & Đường dẫn | Miền xác thực & Quyền | Mã HTTP chính | Mô tả nghiệp vụ & Ràng buộc chính |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `POST /api/auth/login` | Public *(Email + Password)* | `200, 401, 429` | Xác thực mật khẩu băm Argon2id, cấp `accessToken` JWT (15 phút). Sai email/mật khẩu trả chung 1 thông báo `401`. |
| 2 | `POST /api/firmware` | JWT (`DEVELOPER`) | `201, 400, 403, 409` | Tải gói firmware + metadata (`model`, `versionNo`, `minRequiredVersion`, `checksum`). Hệ thống kiểm tra SHA-256 thực tế, đẩy file lên S3/MinIO lấy `fileUrl` lưu DB (`UPLOADED`). *(Hoặc 2 bước qua Pre-signed Upload URL với file lớn).* |
| 3 | `PATCH /api/firmware/{id}/approve` | JWT (`QA`, `uploadedBy ≠ actorId`) | `200, 403, 404, 409` | Phê duyệt **4-mắt**: tự duyệt trả `403 FOUR_EYES_VIOLATION`; không ở trạng thái `UPLOADED` trả `409`. |
| 4 | `PATCH /api/firmware/{id}/deprecate` | JWT (`ADMIN`) | `200, 403, 404, 409` | Thu hồi khẩn cấp firmware lỗi (`APPROVED → DEPRECATED`), khóa không cho chiến dịch mới/wave mới sử dụng. |
| 5 | `GET /api/firmware` | JWT *(Mọi vai trò)* | `200, 401` | Phân trang & lọc theo `model`, `status` (`OPERATOR` mặc định lọc bản `APPROVED`/`DEPRECATED`). |
| 6 | `GET /api/devices` | JWT *(Mọi vai trò, Read-only)* | `200, 401` | Phân trang & lọc theo `groupId`, `model`, `currentFirmwareId`, `connectivity` (`ONLINE`/`OFFLINE`). Không bao giờ trả `secret`. |
| 7 | `GET /api/devices/{id}/history` | JWT (`OPERATOR`, `QA`, `ADMIN`) | `200, 403, 404` | Lịch sử các phiên bản firmware thiết bị đã chạy ổn định (`device_firmware_histories`) kèm lịch sử task. |
| 8 | **`POST /api/campaigns` `(*)`** | JWT (`OPERATOR`) | `201, 400, 401, 403, 404, 409` | Tạo chiến dịch triển khai theo đợt (`1% → 10% → 50% → 100%`), ngưỡng `failureThresholdPercent`, `maxConcurrentDevices`. |
| 9 | `PATCH /api/campaigns/{id}/start` | JWT (`OPERATOR`) | `200, 403, 404, 409` | Lấy `Lock(targetGroupId)`, lọc thiết bị tương thích, sinh `device_tasks (PENDING)`, mở Wave 1 (`RUNNING`). |
| 10 | `PATCH /api/campaigns/{id}/pause` | JWT (`OPERATOR`) | `200, 403, 404, 409` | Tạm dừng chiến dịch đang `RUNNING → PAUSED` (máy đang flash dở vẫn hoàn tất an toàn). |
| 11 | `PATCH /api/campaigns/{id}/resume` | JWT (`OPERATOR`) | `200, 403, 404, 409` | Tiếp tục chiến dịch từ `PAUSED → RUNNING` sau khi đã xử lý sự cố. |
| 12 | `PATCH /api/campaigns/{id}/abort` | JWT (`OPERATOR`) | `200, 403, 404, 409` | Hủy khẩn cấp (`RUNNING/PAUSED → ABORTED`); chuyển các task `PENDING` sang `FAILED (CAMPAIGN_ABORTED)` để giải phóng `uq_active_device_task`. |
| 13 | `GET /api/campaigns/{id}/progress` | JWT (`OPERATOR`, `QA`, `ADMIN`) | `200, 403, 404` | Thống kê real-time số task theo từng trạng thái, `SuccessRate`, `FailureRate` (theo Wave & cộng dồn), số slot tải đang dùng. |
| 14 | `GET /api/campaigns/{id}/tasks` | JWT (`OPERATOR`, `QA`, `ADMIN`) | `200, 403, 404` | Kết quả chi tiết từng thiết bị trong chiến dịch (phân trang, lọc theo `waveId`, `status`, `errorCode`). |
| 15 | **`POST /api/device-agent/check-in` `(*)`** | **HMAC-SHA256** *(Chỉ Device)* | `200, 400, 401, 403` | Thiết bị báo danh định kỳ (Pull 5' + Jitter): trả về `NO_TASK` hoặc `UPDATE` kèm Pre-signed CDN URL (TTL 15'). |
| 16 | **`POST /api/device-agent/tasks/{taskId}/result` `(*)`** | **HMAC-SHA256** *(Chỉ Device)* | `200, 400, 401, 403, 404, 409` | Thiết bị báo tiến độ trung gian (`DOWNLOADED`, `INSTALLING`, `VERIFYING`) và kết quả cuối (`SUCCESS`, `FAILED`, `ROLLED_BACK`). |
| 17 | `GET /api/audit-logs` | JWT (`ADMIN`) | `200, 401, 403` | Tra cứu lịch sử kiểm toán bất biến: ai (`MEMBER/SYSTEM/DEVICE`), làm gì, trên đối tượng nào, lúc nào. |

> **Giải trình thống nhất cơ chế Upload tại `POST /api/firmware` (`CHK010`):**
> * Trong MVP (`Sequence Diagram 1`), Developer gửi `multipart/form-data` gồm metadata + file `.bin` qua `Firmware Service`: backend tính trực tiếp `SHA-256` đối chiếu với `checksum` khai báo, đẩy file lên S3/MinIO rồi chỉ lưu đường dẫn tham chiếu **`fileUrl` (file reference)** vào bảng `firmware_versions`.
> * Với các gói image dung lượng lớn trên môi trường Production, luồng tương đương là xin `Pre-signed Upload URL` đẩy thẳng lên S3 staging, sau đó gọi `POST /api/firmware` gửi metadata + `fileUrl` để `Firmware Service` xác thực `SHA-256` trước khi ghi DB. Cả hai cách đều đảm bảo Database **chỉ lưu `fileUrl` tham chiếu**, không bao giờ lưu BLOB nhị phân trong PostgreSQL.

---

## 2. ÁP DỤNG NGUYÊN TẮC RESTFUL & VÌ SAO TÁCH 2 MIỀN XÁC THỰC (NỘI DUNG SLIDE 12)

### 2.1. Bốn nguyên tắc thiết kế RESTful chuẩn mực
1. **Định danh bằng Danh từ (Resource Nouns), chuyển trạng thái qua Sub-resource rõ nghĩa:**
   * Dùng danh từ số nhiều cho tài nguyên cốt lõi: `/api/firmware`, `/api/devices`, `/api/campaigns`, `/api/audit-logs` (tuyệt đối không đặt `/api/createCampaign` hay `/api/getDeviceList`).
   * Với các chuyển dịch máy trạng thái phức tạp có kiểm tra điều kiện nghiệp vụ riêng (`/approve`, `/deprecate`, `/start`, `/pause`, `/resume`, `/abort`), dùng **`PATCH /api/{resource}/{id}/{transition}`** để thể hiện cập nhật một phần trạng thái vòng đời một cách tường minh và an toàn.
2. **Đúng ngữ nghĩa HTTP Verb & Tính lũy đẳng (Idempotency):**
   * `GET` chỉ đọc (an toàn, không hiệu ứng phụ); `POST` tạo mới tài nguyên hoặc gửi sự kiện báo danh/kết quả; `PATCH` chuyển đổi trạng thái từng phần. Báo cáo `/result` gửi trùng `(taskId, attempt, stage)` được thiết kế lũy đẳng trả `200 OK (duplicate: true)`.
3. **Ngữ nghĩa mã trạng thái HTTP phân tầng chính xác:**
   * `200 OK` / `201 Created` (thành công) · `400 Bad Request` (sai schema/tham số đầu vào) · `401 Unauthorized` (chưa xác thực hoặc sai chữ ký/hết hạn token/replay nonce) · `403 Forbidden` (đã xác thực nhưng sai vai trò RBAC, vi phạm Four-eyes `FOUR_EYES_VIOLATION`, hoặc thiết bị báo hộ máy khác `TASK_NOT_OWNED`) · `404 Not Found` (không tồn tại tài nguyên) · `409 Conflict` (đúng quyền nhưng **sai trạng thái máy trạng thái**, trùng phiên bản, hoặc xung đột active task).
4. **Cấu trúc phản hồi (Response Envelope) đồng nhất 100%:**
   * Mọi thành công và lỗi đều trả `{ "status": <code>, "message": "<human_readable>", "data": <object|null> }` giúp Frontend và Device Agent C/Rust parse thống nhất bằng một trình xử lý duy nhất.

### 2.2. Vì sao 2 Endpoint Thiết bị (`/api/device-agent/*`) bắt buộc dùng xác thực khác Endpoint Quản trị?
| Tiêu chí | Endpoint Quản trị (`/api/*`) — **JWT Bearer** | Endpoint Thiết bị (`/api/device-agent/*`) — **HMAC-SHA256 / mTLS** |
| :--- | :--- | :--- |
| **Bản chất định danh** | Con người đăng nhập tương tác qua trình duyệt, có phiên làm việc ngắn hạn (`15 phút`) và vai trò RBAC (`DEVELOPER`, `QA`, `OPERATOR`, `ADMIN`). | `100.000` thiết bị phần cứng nhúng chạy tự động 24/7 không có người gõ mật khẩu; định danh gắn cứng với `serialNo` và khóa nạp từ nhà máy. |
| **Bảo vệ toàn vẹn & Chống Replay** | Dựa trên TLS + thời hạn `exp` ngắn + thu hồi `jti`. | Ký **6 thành phần** `HMAC-SHA256(serialNo + timestamp + nonce + METHOD + PATH + SHA256(body))`: khóa chặt cả nội dung `body` (chống sửa lén `stage` thành `SUCCESS`) và chặn phát lại bằng cửa sổ `±300s` + **Nonce dùng 1 lần**. |
| **Bán kính thiệt hại (Blast Radius)** | Lộ 1 JWT chỉ ảnh hưởng 1 phiên người dùng trong vài phút. | Nếu dùng chung khóa ký JWT cho thiết bị, lộ khóa sẽ giả mạo được toàn bộ `100.000` máy. Dùng `secret` riêng từng máy tại `device_credentials`/KMS giúp **lộ 1 máy chỉ ảnh hưởng đúng 1 máy đó** và không bao giờ leo thang sang API quản trị Web. |

---

## 3. ĐẶC TẢ CHI TIẾT 3 ENDPOINT ĐÁNH DẤU `(*)`

### 3.1. Endpoint `(*)` #1: `POST /api/campaigns` *(Tạo chiến dịch — OPERATOR)*
* **Headers:** `Authorization: Bearer <JWT_OPERATOR>` · `Content-Type: application/json`
* **Request Body:**
  ```json
  {
    "name": "Rollout v2.4.1 - ISP-A Hanoi",
    "firmwareId": "7f3c9a12-4b10-4e8e-9c1a-2b5f8d901234",
    "targetGroupId": "3a8d1b20-91e4-4c77-8012-9f4a1c3d5678",
    "failureThresholdPercent": 5.0,
    "maxConcurrentDevices": 500,
    "scheduledAt": "2026-11-25T18:00:00Z",
    "waves": [
      { "waveOrder": 1, "rolloutPercentage": 1.0,   "minSuccessRateToProceed": 95.0 },
      { "waveOrder": 2, "rolloutPercentage": 10.0,  "minSuccessRateToProceed": 95.0 },
      { "waveOrder": 3, "rolloutPercentage": 50.0,  "minSuccessRateToProceed": 95.0 },
      { "waveOrder": 4, "rolloutPercentage": 100.0, "minSuccessRateToProceed": 95.0 }
    ]
  }
  ```
* **Response `201 Created`:**
  ```json
  {
    "status": 201,
    "message": "created",
    "data": {
      "campaignId": "c19e4b88-0a22-4f9b-b123-8899aabbccdd",
      "status": "SCHEDULED",
      "firmwareId": "7f3c9a12-4b10-4e8e-9c1a-2b5f8d901234",
      "targetGroupId": "3a8d1b20-91e4-4c77-8012-9f4a1c3d5678",
      "wavesCount": 4,
      "createdBy": "mem-operator-01"
    }
  }
  ```
* **Status Codes:** `201` (Tạo thành công) · `400` (`rolloutPercentage` không tăng dần tới 100% hoặc ngưỡng lỗi ≤ 0) · `401` (Thiếu/hết hạn JWT) · `403` (Role không phải `OPERATOR`) · `404` (`firmwareId`/`targetGroupId` không tồn tại) · `409` (`FIRMWARE_NOT_APPROVED` khi bản firmware mới `UPLOADED` hoặc đã `DEPRECATED`).

---

### 3.2. Endpoint `(*)` #2: `POST /api/device-agent/check-in` *(Thiết bị báo danh — Device)*
* **Headers:** `X-Device-Serial`, `X-Timestamp`, `X-Nonce`, `X-Signature` *(HMAC-SHA256 hex)*
* **Request Body:**
  ```json
  {
    "serialNo": "DSN-H660-0001",
    "model": "DASAN-H660GM",
    "currentVersion": "2.3.0",
    "activePartition": "A"
  }
  ```
* **Response `200 OK` *(Khi có tác vụ & xin được slot tải)*:**
  ```json
  {
    "status": 200,
    "message": "success",
    "data": {
      "action": "UPDATE",
      "task": {
        "taskId": "9b1c7d22-61a4-4f12-9a01-334455667788",
        "attempt": 1,
        "taskStatus": "DOWNLOADING",
        "toVersion": "2.4.1",
        "downloadUrl": "https://cdn.dasan.local/fw/DASAN-H660GM/2.4.1.bin?expires=1795000900&sig=...",
        "checksum": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
      },
      "nextCheckInSeconds": 300,
      "serverTime": "2026-11-24T02:00:00Z"
    }
  }
  ```
  *(Khi không có việc / ngoài khung giờ bảo trì / hết slot tải: trả `"200 OK"` với `"action": "NO_TASK", "task": null`).*
* **Status Codes:** `200` (`UPDATE` hoặc `NO_TASK`) · `400` (Sai JSON hoặc `model` lệch đăng ký) · `401` (Sai chữ ký HMAC, lệch giờ > 300s, `NONCE_REUSED`, hoặc serial không tồn tại — cố ý không trả 404 để chống dò quét serial) · `403` (`body.serialNo` khác serial trong header đã ký).

---

### 3.3. Endpoint `(*)` #3: `POST /api/device-agent/tasks/{taskId}/result` *(Báo tiến độ & kết quả — Device)*
* **Headers:** `X-Device-Serial`, `X-Timestamp`, `X-Nonce`, `X-Signature` *(HMAC-SHA256 hex)*
* **Request Body:**
  ```json
  {
    "attempt": 1,
    "stage": "ROLLED_BACK",
    "reportedVersion": "2.3.0",
    "activePartition": "A",
    "errorCode": "ERR_WATCHDOG_BOOT_TIMEOUT",
    "errorMessage": "Watchdog: 3 lan boot loi tren bank B"
  }
  ```
  *(`stage` hợp lệ: `DOWNLOADED` [trả slot tải, sang `INSTALLING`], `INSTALLING`, `VERIFYING`, `SUCCESS`, `FAILED`, `ROLLED_BACK`).*
* **Response `200 OK`:**
  ```json
  {
    "status": 200,
    "message": "success",
    "data": {
      "taskId": "9b1c7d22-61a4-4f12-9a01-334455667788",
      "status": "ROLLED_BACK",
      "attempt": 1,
      "duplicate": false,
      "nextEligibleAt": null
    }
  }
  ```
* **Status Codes:** `200` (Cập nhật thành công hoặc bản tin gửi trùng lũy đẳng `duplicate: true`) · `400` (`stage` không hợp lệ) · `401` (Lỗi xác thực HMAC / Replay Nonce) · `403` (`TASK_NOT_OWNED` — báo kết quả cho task của thiết bị khác) · `404` (`taskId` không tồn tại) · `409` (`INVALID_TRANSITION` đi lùi trạng thái hoặc `STALE_ATTEMPT` báo kết quả của lượt retry cũ).
