# TEAM · Day 25

- Mã nhóm: BFTS
- Lớp: 23A (theo Day 24)

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603069 | Lã Thái Hòa | P1 | Điều phối, T1 và QC, giữ lo1–lo2 |
| 2A202603180 | Phan Lê Hoàng Phúc | P2 | Kế hoạch, mã lỗi, nguyên nhân gốc, giữ lo3 |
| 2A202603045 | Nguyễn Thế Phách | P3 | CVAT, máy chung, nhật ký mở box và sửa, giữ lo4 |
| 2A202603167 | Trịnh Đức Mạnh | P4 | Script, phép sửa và báo cáo trước/sau, giữ lo5 |
| 2A202603133 | Nguyễn Huy Vượng | P5 | Báo cáo lỗi model, ticket, slide và hồ sơ nộp, giữ lo6 |

Danh sách và thứ tự theo Day 24. MSSV đối chiếu với danh sách nhóm.

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P2 |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P4 |
| Phụ trách nhật ký mở box và sửa, ngân sách | P3 |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P1 |
| Báo cáo lỗi model, phiếu lỗi, slide và hồ sơ nộp | P5 |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
