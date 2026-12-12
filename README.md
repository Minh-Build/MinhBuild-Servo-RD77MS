# Servo_RD77MS – Đồng bộ 2 trục bằng Simple Motion RD77MS (R02CPU)

Bài học điều khiển 2 trục servo bằng module Simple Motion **RD77MS** (không dùng Motion CPU).

| File | Nội dung |
|---|---|
| `Servo2Axis_RD77MS.gx3` | Project GX Works3 (R02CPU + RD77MS) |
| `Huong_dan_dong_bo_2_truc_RD77MS.pptx` | Tài liệu hướng dẫn |
| `src/Pxx_*.txt` | Ladder dạng text (P00 chung, P05 dữ liệu cam, P10 chạy cùng lúc, P20 nội suy, P30 gantry, P40 bánh răng, P50 cam, P60 bám) |
| `src/genxml.py` | Sinh XML (Simulink PLC Coder XML) để import vào GX Works3 |
| `src/make_cams.py`, `src/cam_points.csv` | Sinh dữ liệu cam |
| `src/comments.py`, `COMMENT*.csv` | Chú thích thiết bị |
| `Servo2Axis_programs.xml`, `export_test*.xml`, `test_import.xml` | XML xuất/nhập thử nghiệm |

Cùng bộ với: `MinhBuild-Motion` (Motion CPU R32MT) và `MinhBuild-Scada`.
Quy tắc làm việc nhiều PC: `git pull` trước khi làm; không mở cùng một `.gx3` trên 2 máy; xong thì commit + push.
