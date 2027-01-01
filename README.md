# Mockup bìa sách

Thả bìa vào trang, tự ra mockup 4 kiểu: thẳng đứng, nghiêng thấy độ dày, nghiêng thấy gáy, nằm nghiêng. Tải về là PNG trong suốt.

Có từ 2 bìa trở lên thì bấm **Ghép combo** để ghép tối đa 5 cuốn vào một hình: cạnh nhau, xòe quạt, chồng lên nhau.

Dùng tại: https://minhdungtran49.github.io/mockup-bia-sach/

- `index.html`: toàn bộ công cụ. Ảnh bìa được xử lý trên máy người dùng, không gửi đi đâu.
- `lam-net.json`: mô hình làm nét.

- `tach-nen.html`, `tach-nen-worker.js`, `tach-nen-isnet.onnx`: trang tách nền sản phẩm, cũng chạy hoàn toàn trên máy người dùng.

## Thành phần bên thứ ba

Mô hình tách nền là isnet-general-use của [DIS / IS-Net](https://github.com/xuebinqin/DIS), giấy phép Apache 2.0, xem `LICENSE-ISNet.txt`. Trọng số đã được nén xuống 8 bit.

Mô hình làm nét chuyển đổi từ realesr-general-x4v3 của [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN), giấy phép BSD 3-Clause, xem `LICENSE-Real-ESRGAN.txt`.
