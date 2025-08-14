import os
import datetime
import subprocess
import time
import cv2

def main():
    print("[DEBUG] separateScreen.py 실행됨")

    SOURCE_DIR = r"C:\Project\imageLearningforAppTest\imageSource"
    SEPARATE_DIR = r"C:\Project\imageLearningforAppTest\separateImage"

    for path in [SOURCE_DIR, SEPARATE_DIR]:
        if not os.path.exists(path):
            os.makedirs(path)

    now = datetime.datetime.now()
    timestamp = now.strftime('%Y%m%d_%H%M%S')

    capture_filename = f"screenCapture_{timestamp}.png"
    separate_filename = f"separateImage_{timestamp}.png"

    capture_path = os.path.join(SOURCE_DIR, capture_filename)
    separate_path = os.path.join(SEPARATE_DIR, separate_filename)

    N = 5
    LINE_COLOR = (0, 0, 255)
    LINE_THICKNESS = 3

    # ==========================
    # [NEW] ADB 파일 방식 캡처
    # ==========================

    display_id = "4630947232161729154"   # 실제 디스플레이 ID로 변경
    device_path = f"/sdcard/{capture_filename}"
    local_path = capture_path

    try:
        # 1. 모바일에서 스크린샷 캡쳐 (실제 display-id 지정)
        adb_cmd_capture = [
            "adb", "shell", "screencap",
            "-d", display_id,
            "-p", device_path
        ]
        subprocess.run(adb_cmd_capture, check=True)
        time.sleep(0.5)

        # 2. PC로 파일 복사
        adb_cmd_pull = [
            "adb", "pull",
            device_path,
            local_path
        ]
        subprocess.run(adb_cmd_pull, check=True)
        time.sleep(0.5)

        # 3. 모바일에서 파일 삭제(선택)
        adb_cmd_delete = [
            "adb", "shell", "rm",
            device_path
        ]
        subprocess.run(adb_cmd_delete, check=True)

        print(f"[INFO] 스크린샷 저장 완료: {local_path}")

    except subprocess.CalledProcessError as e:
        print("[ERROR] ADB 캡처 실패:", e)
        return

    if not os.path.exists(local_path):
        print("[ERROR] 캡처 파일이 존재하지 않습니다.")
        return

    img = cv2.imread(local_path)
    if img is None:
        print("[ERROR] 캡처 이미지를 읽을 수 없습니다.")
        return

    print(f"[DEBUG] 이미지 로딩 성공. size = {img.shape}")

    height, width = img.shape[:2]

    block_w = width / N
    block_h = height / N

    for i in range(1, N):
        x = int(i * block_w)
        cv2.line(
            img,
            (x, 0),
            (x, height),
            LINE_COLOR,
            LINE_THICKNESS
        )

    for j in range(1, N):
        y = int(j * block_h)
        cv2.line(
            img,
            (0, y),
            (width, y),
            LINE_COLOR,
            LINE_THICKNESS
        )

    cv2.imwrite(separate_path, img)
    print(f"[INFO] 분할 이미지 저장 완료 → {separate_path}")
    print("[DEBUG] main() 끝남")

if __name__ == "__main__":
    main()
