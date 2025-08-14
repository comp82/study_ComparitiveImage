import subprocess
import os
import time
from datetime import datetime

def xmlDump():
    try:
        # Run the XML dump command
        subprocess.run(["adb", "shell", "uiautomator", "dump"], check=True)
        time.sleep(0.5)  # Wait for a second to ensure the dump is complete

        # 파일명에 현재 날짜와 시간 추가
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        save_dir = "C:\\Project\\imageLearningforAppTest\\temp_xmlDump"
        os.makedirs(save_dir, exist_ok=True)
        local_path = os.path.join(save_dir, f"window_dump_{timestamp}.xml")

        subprocess.run(["adb", "pull", "/sdcard/window_dump.xml", local_path], check=True)
        time.sleep(0.5)  # Wait for a second to ensure the dump is complete

    except subprocess.CalledProcessError as e:
        print(f"An error occurred while running xmlDump.py: {e}")
    else:
        print(f"xmlDump.py executed successfully. Saved as {local_path}")

def capture_mobile_screen(
    save_dir="c:\\Project\\imageLearningforAppTest\\imageSource",
    display_id="4630947232161729154"  # Display 4630947232161729154 (HWC display 0): port=130 # 실제 디스플레이 ID로 변경
    # display_id="4630947232161729155"  # Display 4630947232161729155 (HWC display 1): port=131 # 실제 디스플레이 ID로 변경
):
    os.makedirs(save_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    device_path = f"/sdcard/screencap_{timestamp}.png"
    local_path = os.path.join(save_dir, f"screencap_{timestamp}.png")

    try:
        # 1. 모바일에서 스크린샷 캡쳐 (실제 display-id 지정)
        subprocess.run(["adb", "shell", "screencap", "-d", display_id, "-p", device_path], check=True)
        time.sleep(0.5)
        # 2. PC로 파일 복사
        subprocess.run(["adb", "pull", device_path, local_path], check=True)
        time.sleep(0.5)
        # 3. 모바일에서 파일 삭제(선택)
        subprocess.run(["adb", "shell", "rm", device_path], check=True)
        print(f"스크린샷 저장 완료: {local_path}")
    except subprocess.CalledProcessError as e:
        print("스크린샷 캡쳐 중 오류 발생:", e)

if __name__ == "__main__":
    capture_mobile_screen()
    xmlDump()