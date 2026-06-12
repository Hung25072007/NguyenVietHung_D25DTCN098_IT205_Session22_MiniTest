import logging 

# Cấu hình logging hệ thống 
logging.basicConfig(
    level=logging.DEBUG, 
    format="%(levelname)s: %(message)s"
) 
logger = logging.getLogger(__name__) 

def get_discount_rate(tier: str, quantity: int) -> float: 
    """Trả về tỷ lệ chiết khấu dựa trên hạng thành viên và số lượng""" 
    logger.debug(f"Đang tính toán chiết khấu cho hạng {tier} với số lượng {quantity}") 
    
    if quantity <= 0: 
        # SỬA LỖI RUNTIME: Bắn ra ngoại lệ khi số lượng không hợp lệ
        raise ValueError("Quantity must be positive") 

    # Xác định tỷ lệ chiết khấu cơ bản 
    if tier == "silver": 
        rate = 0.05 
    elif tier == "gold": 
        rate = 0.10 
    elif tier == "diamond": 
        rate = 0.15 
    else: 
        rate = 0.0 

    # SỬA LỖI LOGIC: Thưởng thêm nếu mua số lượng lớn (từ 50 sản phẩm trở lên)
    if quantity >= 50: 
        rate += 0.05 # Sửa thành cộng thêm vào biến rate hiện tại
        
    return rate 

def calculate_agency_total(price: float, quantity: int, tier: str) -> float: 
    """Tính tổng tiền sau chiết khấu cho đại lý""" 
    if price < 0: 
        raise ValueError("Đơn giá không được âm") 
        
    rate = get_discount_rate(tier, quantity) 
    
    # SỬA LỖI LOGIC: Công thức đúng phải là (1 - rate) 
    final_price = price * (1 - rate) * quantity 
    
    logger.info(f"Kết quả: Tổng tiền = {final_price}") 
    return final_price 

if __name__ == "__main__": 
    calculate_agency_total(100, 50, "gold") 
    
    try:
        calculate_agency_total(100, -5, "silver") 
    except ValueError as e:
        logger.error(f"Lỗi: {e}")