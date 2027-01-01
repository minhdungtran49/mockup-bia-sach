# Mockup bìa sách

**Trang Tách nền đang tắt** theo yêu cầu (còn nhiều lỗi). `tach-nen.html` chỉ chuyển về trang Mockup. Code đầy đủ ở commit `e766f69`, bản trước đó ở `4dc47d8`. Các phần nói về Tách nền bên dưới là để dùng khi bật lại. Không tự bật lại.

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
- Nút Copy và Tải nằm dưới ảnh, không che bìa.
- Không chắc thì không tự cắt: giữ nguyên ảnh và nhắc người dùng.

## Hàm chính trong `index.html`
- `findCover`: tìm khung bìa trên nền trắng. Có bản sao trong `tach-nen.html`, sửa thì sửa cả hai.
- `findWrap` / `useWrap` / `edit`: bìa trải. Đọc dấu cắt, tìm nếp gáy, bảng kéo đường cắt.
- `makeBook` (thẳng đứng), `make3D` (hai kiểu nghiêng), `makeLie` (nằm nghiêng), `warp` (dán ảnh theo phối cảnh).
- `render` → `shrink` → `toBlob`: xuất ảnh. `download`, `copy`: tải và copy.
- `upscale`, `enhance`: làm nét bìa cao dưới 1000 px (`LOW`). Cũng có bản sao `upscale` trong `tach-nen.html`.

## Hàm chính trong `tach-nen.html`
- `infer` (ISNet trên cả ảnh) → `focus` (`mainPart` bỏ vật trang trí nhỏ, cắt sát quanh vật chính) → `build` → `compose`.
- `straight`: vật có viền là đa giác ít cạnh (sách, hộp) thì dựng lại từng cạnh thẳng bám theo ảnh gốc, vá chỗ mô hình ăn khuyết. Không hợp thì trả về null và dùng `alphaFor`.
- `upscale` ở đây khác bản trong `index.html`: chạy cho phần sản phẩm dưới 2000 px, ra tối đa 2400 px, tự bỏ qua nếu máy quá chậm.
- Đừng chạy ISNet lần hai trên ảnh đã cắt sát: đã thử, bìa nền trắng bị thủng.
- Bộ ảnh nên thử lại: sách trên nền nhiều đồ trang trí, bìa trắng, sách nằm nghiêng có mảng màu tối, hộp bo góc, chai lọ, nhiều cuốn đứng cạnh nhau.

## Lưu ý khi sửa
- Sửa `tach-nen-worker.js` thì phải đổi `?v=` ở chỗ `new Worker(...)` trong `tach-nen.html`, nếu không trình duyệt giữ bản cũ và trang bị treo.
- Chạy thử phải qua máy chủ, không mở thẳng file: `python3 -m http.server`, rồi vào `http://localhost:8000`.
- Bộ bìa nên thử lại khi đụng tới phần nhận khung: bìa trải có dấu cắt, bìa trải có dải sáng ngang, bìa trải không dấu cắt, sách khổ ngang nền đậm và nền trắng, bìa trắng không viền, bìa trắng có khung kẻ bên trong, ảnh sản phẩm 600 × 600 nền trắng, bìa vuông.
- `index.html` còn một bản trong Claude (artifact "Mockup bìa sách"). Các đoạn có `HOST` / `window.claude` là để bản đó chạy được, đừng xóa.

## Việc đang để ngỏ
1. Ghép 2 đến 5 cuốn vào một hình (đứng cạnh nhau, xòe quạt, chồng lên nhau), xuất một PNG trong suốt. Cần ảnh mẫu banner combo của team.
2. Thả thẳng file PDF bìa trải, đọc khổ cắt (TrimBox) trong PDF nếu có.
3. Vẽ khung sách riêng cho kiểu Thẳng đứng, thay khung lấy từ PSD miễn phí chưa rõ giấy phép.
4. Để sau: kiểu bìa cứng, sách đọc từ phải sang trái.
