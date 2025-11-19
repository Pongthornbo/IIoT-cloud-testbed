import os
import time
import random

print(f"--- Starting EMS Simulator (Standalone Mode) ---")

# ---------------------------------------------------------
# ⚙️ ปรับความแรงตรงนี้ (กำหนดค่าเองในโค้ด)
# ---------------------------------------------------------
# ใส่เลขน้อย (เช่น 100)  = CPU ใช้น้อย
# ใส่เลขเยอะ (เช่น 5000) = CPU พุ่งปรี๊ด
MOCK_DATA_COUNT = 5000  
# ---------------------------------------------------------

# ฟังก์ชันเผา CPU (Blackbox ตัวเดิม)
def burn_cpu(row_count):
    if row_count <= 0:
        return
    
    # สูตรเดิม: ยิ่งข้อมูลเยอะ = ยิ่งวนลูปนาน
    iterations = row_count * 5000 
    
    print(f"Simulating processing for {row_count} records...")
    print(f" -> Running {iterations} iterations (CPU Intensive Work)...")
    
    start_time = time.time()
    
    # งานหนักที่กิน CPU จริงๆ
    x = 1.0001
    for _ in range(iterations):
        x = x * x
        if x > 1e200: x = 1.0001
        
    duration = time.time() - start_time
    print(f" -> Done in {duration:.4f} seconds.\n")

# Loop หลักทำงานตลอดเวลา
while True:
    try:
        # จำลองสถานการณ์ว่า "เพิ่งไปดึงข้อมูลมาได้เท่านี้"
        current_count = MOCK_DATA_COUNT
        
        print(f"--- Cycle Start: Inputs = {current_count} ---")
        
        if current_count > 0:
            burn_cpu(current_count)
        else:
            print("No data to process. Idling...")
            
        # พัก 5 วินาทีก่อนรอบถัดไป
        time.sleep(5)

    except KeyboardInterrupt:
        print("Stopping simulator.")
        break
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(5)