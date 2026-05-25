# Hệ thống cần cung cấp giao diện dòng lệnh để điều dưỡng nhập:
# Mã bệnh nhân (Ví dụ: BN999)
# Nhiệt độ cơ thể (Bắt buộc phải lưu là số thực - Float. Ví dụ: 37.5)
# Nhịp tim (Bắt buộc phải lưu là số nguyên - Integer. Ví dụ: 85)

# input 
# mã bệnh nhân string , nhiệt độ float, nhịp tim 85
# output 
# bảng kết quả chuẩn hóa dữ liệu trong bài 

# có 2 cách ép dữ liệu 
# cách 1 ép khi input 
# cách 2 input xong mới ép kiểu 
# số lượng bộ nhớ như nhau, các ghi 1 tối ưu hơn, khả năng debug lỗi cách 1 tối ưu hơn 
# lựa chọn cách 1 dễ dubug hơn và ghi ngắn gọn hơn 

id = input('Nhập mã bệnh nhân: ');
temp = float(input('Nhập nhiệt độ cơ thể của bệnh nhân: '));
heart_rate = int(input('Nhập nhịp tim của bệnh nhân '));

print('--- Kết quả chuẩn hóa dữ liệu ---');
print('Mã bệnh nhân:',id);
print('Nhiệt độ cơ thể:',temp,'độ C');
print('=> Kiểu dữ liệu mà hệ thống ghi nhận:',type(temp));
print('Nhịp tim:',heart_rate,'nhịp/phút');
print('=> Kiểu dữ liệu hệ thống ghi nhận:',type(heart_rate));
print('------------------------------------')
print('Thông báo dữ liệu hợp lệ. Màn hình monitor đã sẵn sàng kết nối!');