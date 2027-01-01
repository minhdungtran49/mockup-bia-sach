# Mockup bìa sách + Tách nền sản phẩm

Công cụ web tĩnh cho team thiết kế, chạy hoàn toàn trên trình duyệt. Trả lời và viết chữ trên giao diện bằng tiếng Việt.
Trang chạy thật: https://minhdungtran49.github.io/mockup-bia-sach/ (GitHub Pages, nhánh `main`, thư mục gốc; đẩy lên `main` là cập nhật sau khoảng 1 phút).
Repo công khai: không đưa ảnh bìa, file PSD hay thông tin nội bộ vào đây.

## File
- `index.html`: trang Mockup bìa. Một file duy nhất, không có bước build. Ảnh khung sách nhúng sẵn trong hằng `BOOK` (dòng rất dài, đừng đọc cả dòng).
- `tach-nen.html`, `tach-nen-worker.js`, `tach-nen-isnet.onnx`: trang Tách nền (ISNet, ONNX Runtime Web, ưu tiên WebGPU, dự phòng WASM).
- `lam-net.json`: Real-ESRGAN x4v3, chạy bằng TensorFlow.js WebGL. Cả hai trang dùng chung.
- `cong-cu/`: script Python đã dùng để nén hai mô hình từ bản gốc. Chỉ cần khi đổi mô hình.

## Quyết định đã chốt
- Thao tác lặp lại rất nhiều nên ưu tiên ít bước, ít nút. Thứ ít dùng để trong Tùy chọn.
- 4 kiểu: `front` thẳng đứng, `pages` thấy độ dày, `spine` thấy gáy, `lie` nằm nghiêng. Không thêm góc mới nếu không được yêu cầu.
- Ảnh tải về: PNG trong suốt, chỉ có cuốn sách, cắt sát mép; có bóng thì sát hết phần bóng. Bóng mặc định tắt.
- Khổ sách luôn theo tỉ lệ bìa. Gáy là màu đều, không chuyển sắc.
- Cỡ mặc định mỗi lần mở trang là Banner (PNG cao 800 px). Cỡ khác tick khi cần, mỗi cỡ một file riêng, không lưu lại.
- Ghép combo: 2 đến 5 cuốn, 3 kiểu `row` cạnh nhau, `fan` xòe quạt, `pile` chồng lên nhau, đều dùng sách thẳng đứng. Bìa đứng cao bằng nhau, bìa vuông và bìa ngang thấp hơn. Không tính vào nút Tải tất cả.
- Nút Copy và Tải nằm dưới ảnh, không che bìa.
- Không chắc thì không tự cắt: giữ nguyên ảnh và nhắc người dùng.

## Hàm chính trong `index.html`
- `findCover`: tìm khung bìa trên nền trắng. Có bản sao trong `tach-nen.html`, sửa thì sửa cả hai.
- `findWrap` / `useWrap` / `edit`: bìa trải. Đọc dấu cắt, tìm nếp gáy, bảng kéo đường cắt.
- `makeBook` (thẳng đứng), `make3D` (hai kiểu nghiêng), `makeLie` (nằm nghiêng), `warp` (dán ảnh theo phối cảnh).
- `place` (chỗ đứng từng cuốn), `makeMix` (vẽ hình ghép), `setMix` / `tray` / `paintMix` (thẻ Ghép combo). Thẻ này là một "bìa" giả có `list`, đi chung luồng `render`, `download`, `copy`.
- `render` → `shrink` → `toBlob`: xuất ảnh. `download`, `copy`: tải và copy.
- `upscale`, `enhance`: làm nét bìa cao dưới 1000 px (`LOW`). Cũng có bản sao `upscale` trong `tach-nen.html`.

## Lưu ý khi sửa
- Sửa `tach-nen-worker.js` thì phải đổi `?v=` ở chỗ `new Worker(...)` trong `tach-nen.html`, nếu không trình duyệt giữ bản cũ và trang bị treo.
- Chạy thử phải qua máy chủ, không mở thẳng file: `python3 -m http.server`, rồi vào `http://localhost:8000`.
- Bộ bìa nên thử lại khi đụng tới phần nhận khung: bìa trải có dấu cắt, bìa trải có dải sáng ngang, bìa trải không dấu cắt, sách khổ ngang nền đậm và nền trắng, bìa trắng không viền, bìa trắng có khung kẻ bên trong, ảnh sản phẩm 600 × 600 nền trắng, bìa vuông.
- `index.html` còn một bản trong Claude (artifact "Mockup bìa sách"). Các đoạn có `HOST` / `window.claude` là để bản đó chạy được, đừng xóa.

## Việc đang để ngỏ
1. Thả thẳng file PDF bìa trải, đọc khổ cắt (TrimBox) trong PDF nếu có.
2. Vẽ khung sách riêng cho kiểu Thẳng đứng, thay khung lấy từ PSD miễn phí chưa rõ giấy phép.
3. Để sau: kiểu bìa cứng, sách đọc từ phải sang trái.
