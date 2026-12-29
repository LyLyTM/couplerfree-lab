# couplerfree-lab

Mô hình đồ chơi chính xác (exact toy models) quanh các con số headline
của cổng hai qubit với coupler không cần đường điều khiển riêng.

**English summary:** Exact, standard-library-only toy models around the
headline numbers of arXiv:2612.41267: a simulated controlled-Z gate
with fidelity exceeding 99.99% within 47.5 ns in the absence of
decoherence, XY coupling and residual ZZ vanishing simultaneously at
the decoupling point, and the coupler control line removed by tuning
qubit frequency instead. The two qualifiers — simulated, no
decoherence — are modelled explicitly; no device or measurement from
the paper is reproduced.

## Nguồn số liệu

Chỉ đọc abstract của arXiv:2612.41267, "Tunable Coupling Scheme with
Control-Free Coupler for Two-Qubit Gates" (Luojia Xu, Haifeng Yu,
Xuegang Li, nộp 24/12/2026): nền tảng siêu dẫn, coupling cảm ứng
tương hỗ (mutual inductance) chỉnh bằng tần số qubit thay vì tần số
coupler nên bỏ được đường điều khiển coupler; tại điểm tách
(decoupling point) coupling XY và tương tác ZZ dư triệt tiêu đồng
thời; cổng controlled-Z **mô phỏng** đạt fidelity **vượt 99,99%**
trong **47,5 ns khi không có decoherence**; đề xuất thêm sơ đồ đường
XYZ. Abstract không nêu leakage, số đo crosstalk, nhiệt độ, loại
qubit, tần số/cường độ coupling, T1/T2, kích thước mảng hay kết quả
phần cứng thật — mọi thứ ngoài headline trên là hình thức hoá tự dựng
và ghi rõ như vậy.

## Phát hiện chính (kiểm chứng bằng test + benchmark)

- **Ngân sách lỗi rất mỏng.** Fidelity vượt 99,99% nghĩa là infidelity
  < 1/10.000, trải đều trên 47,5 ns là < 1/475.000 mỗi ns. Thông
  lượng nối tiếp 400.000.000/19 ≈ 21,05 triệu cổng CZ/giây; ở biên
  infidelity, 10.000 cổng chứa một lỗi kỳ vọng và tốn đúng 475 µs
  thời gian cổng. Xác suất không lỗi (1−e)^N exact: N=100 còn
  0,990049, N=1.000 còn 0,904833, N=10.000 còn 0,367861; census bước
  100: giữ ≥99% tới N=100, ≥90% tới N=1.000, ≥50% tới N=6.900.
- **Điều kiện "không decoherence" gánh toàn bộ headline.** Mô hình đồ
  chơi lỗi decoherence t/T_coh: T_coh=100 µs cho lỗi 0,000475 — gấp
  4,75 lần toàn bộ ngân sách 1/10.000; T_coh=10 µs gấp 47,5 lần. Điểm
  hoà vốn đúng 475 µs: chỉ khi thời gian kết hợp vượt 475 µs thì hạng
  tử bị tắt trong headline mới nhỏ hơn ngân sách; census lưới
  {10,…,1000} µs chỉ 3/8 điểm đạt ≤ ngân sách, 1/8 đạt ≤ nửa ngân
  sách. Đây là số học quanh điều kiện của abstract, không phải số đo
  thiết bị.
- **Pha CZ và dung sai.** Pha điều kiện π trong 47,5 ns cần tốc độ ZZ
  ζ=1/(2t)=200/19 ≈ 10,526 MHz. Lỗi pha δ gây infidelity trung bình
  (3/10)(1−cos δ) (bao exact bằng bất đẳng thức Taylor): δ=0,0258 rad
  còn dưới 1/10.000, δ=0,0259 rad đã vượt — dung sai pha ≈1,48°.
  Quy ra jitter thời gian cổng: chỉ ≈0,390–0,392 ns. ZZ dư tại điểm
  tách, tính theo tỉ lệ r của tốc độ bật, phải giữ r < 0,00822 (dưới
  0,83%) để pha tích lũy trong một thời gian cổng không phá ngân sách.
- **Chia ngân sách:** k nguồn lỗi chia đều thì mỗi nguồn < 1/(10.000k)
  — 4 nguồn (ví dụ coherent, leakage, ZZ dư, decoherence) mỗi nguồn
  chỉ còn 1/40.000 = 2,5e-5.
- **Bỏ đường coupler tiết kiệm gần nửa số dây (mô hình đồ chơi).**
  Lưới qubit n×n, 2 dây/qubit + 1 dây coupler/cạnh lưới: tỉ lệ dây
  tiết kiệm 1/3 (2×2), 9/19 ≈ 47,37% (10×10), 49/99 ≈ 49,49% (50×50),
  tiến tới 1/2 từ dưới. Abstract chỉ khẳng định bỏ được đường điều
  khiển coupler; cách đếm dây là tự dựng.
- **Triệt tiêu đồng thời là điểm thiết kế, độ dốc mới quyết định độ
  bền.** Mô hình đồ chơi lệch x quanh điểm tách: |XY| tuyến tính,
  |ZZ| bậc hai — tại x=1/10, XY còn 1/10 trong khi ZZ còn 1/100.
  Một núm chỉnh triệt tiêu hai đại lượng cùng lúc là khẳng định của
  bài báo; số mũ ở đây chỉ minh hoạ, abstract không cho độ dốc.

## Chạy

```bash
python3 -m unittest discover -s tests -v   # 15 test
python3 benchmarks/bench.py                # 7 bảng exact
```

Thư viện chuẩn thuần Python, số học `Fraction` chính xác, bao hữu tỉ
của π bề rộng 10⁻⁶.

## Giới hạn

Chỉ abstract được đọc; không tái lập mô hình cảm ứng tương hỗ, xung
điều khiển, mô phỏng fidelity hay sơ đồ XYZ gốc; không có leakage,
crosstalk định lượng, T1/T2 hay phần cứng thật. Lỗi decoherence
t/T_coh, đếm dây lưới và số mũ lệch XY/ZZ đều là mô hình đồ chơi ghi
rõ. "Vượt 99,99%" chỉ cho chặn trên infidelity — giá trị thật có thể
nhỏ hơn nhiều, headline không phân biệt được.
