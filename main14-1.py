from gpiozero import MotionSensor # gpiozero 라이브러리에서 인체 감지 센서 전용 클래스 MotionSensor를 가져온다. 
import time # 촬영 간격 조절할 때 사용할 sleep 기능을 사용하기 위해 불러온다.
from picamera2 import Picamera2 # 라즈베리파이의 최신 카메라 제어 라이브러리 Picamera2를 가져온다.
import datetime # 사진 파일명에 촬영 당시의 정확한 날짜와 시간을 기록하기 위해 불러온다.

pirPin = MotionSensor(16) # GPIO 16번 핀에 연결된 PIR 센서를 pirPin이라는 객체로 생성한다.

picam2 = Picamera2() # 웹 캠을 제어하기 위한 카메라 객체를 생성한다. 
camera_config = picam2.create_preview_configuration() # 웹 캠의 미리보기 및 내부 동작을 위한 기본 설정값을 생성한다.
picam2.configure(camera_config) # 생성된 설정값을 웹 캠 하드웨어에 적용한다. 
picam2.start() # 웹 캠을 활성화하여 언제든 촬영할 수 있는 상태로 만든다. 

try:
    while True: # 강제로 종료하기 전까지 무한 반복 루프한다. 
        try:
            sensorValue = pirPin.value # PIR 센서로부터 현재 값(감지 시 1, 미감지 시 0)을 읽어와 sensorValue 변수에 저장한다.
            if sensorValue == 1: # 만약 센서 값이 1이라면(움직임이 감지 되었다면) 아래 코드를 실행한다. 
                now = datetime.datetime.now() # 움직임이 감지된 정확한 현재 시점의 날짜와 시간 정보를 가져온다.
                print(now) # 감지된 시각을 터미널 창에 출력하여 실시간 동작 상태를 확인한다. 
                fileName = now.strftime('%Y-%m-%d %H:%M:%S') # 가져온 시간 정보를 연-월-일 시:분:초 형태의 문자열로 변환하여 파일 이름으로 준비한다.
                picam2.capture_file(fileName + '.jpg') # 현재 웹 캠에 보이는 장면을 캡쳐하여 앞서 만든 파일 이름의 .jpg 파일로 저장한다.
                time.sleep(0.5) # 한 번 감지되었을 때 너무 많은 사진이 연속으로 찍히는 것을 방지하기 위해 0.5초 동안 대기한다.
        except: # 루프 내부에서 에러가 발생하더라도 프로그램을 중단하지 않고 다음 반복으로 넘어간다.
            pass 

except KeyboardInterrupt: # Ctrl + c를 눌러 강제로 종료한다.
    pass # 강제 종료 시 발생하는 에러 메시지를 화면에 띄우지 않고 프로그램을 종료한다.