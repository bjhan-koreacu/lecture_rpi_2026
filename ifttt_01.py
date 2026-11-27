import time
import requests

try:
    # IFTTT Request 보내기
    r = requests.post(
        'https://maker.ifttt.com/trigger/(이벤트명 입력)/with/key/(자신의 KEY 입력)',
        params={"value1":"none","value2":"none","value3":"none"},
        timeout=10)

    # 응답 결과 출력
    print(r.status_code)
    print(r.text)

    # 10초 기다리기
    print("Waiting for 10 seconds")
    time.sleep(10)

except KeyboardInterrupt:
    print("END")
