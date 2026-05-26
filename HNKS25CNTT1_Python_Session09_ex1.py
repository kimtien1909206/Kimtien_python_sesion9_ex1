"""
Sau khi chạy dòng lệnh dưới đây, danh sách delivery_orders thay đổi như thế nào?
         +['GE000', 'GE001', 'GE002', 'GE003-CANCEL', 'GE004']
Vì sao dòng sau sửa sai đơn hàng cần cập nhật?
         + Sau khi chèn "GE000" vào đầu danh sách, vị trí các phần tử đã thay đổi.
Phương thức remove() xóa phần tử theo giá trị hay theo vị trí?
         + remove() xóa phần tử theo giá trị.
Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh như thế nào?
         + delivery_orders.remove("GE003-CANCEL")
Phương thức pop() có tác dụng gì?
         + pop():
               Xóa phần tử khỏi danh sách
               Đồng thời trả về phần tử vừa bị xóa
Vì sao chương trình báo lỗi khi in biến transferred_order?
         + Vì biến transferred_order chưa được tạo.


"""
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")
transferred_order = delivery_orders.pop()
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)