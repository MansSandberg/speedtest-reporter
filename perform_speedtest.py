import speedtest
import numpy
import time
from datetime import datetime

def measure_speed():
    servers = []
    # If you want to test against a specific server
    # servers = [1234]

    threads = None
    # If you want to use a single threaded test
    # threads = 1

    s = speedtest.Speedtest()
    s.get_servers(servers)
    s.get_best_server()
    s.download(threads=threads)
    s.upload(threads=threads)
    s.results.share()

    res = s.results.dict()
    # print(res)
    return res['download'], res['upload'], res['ping']


def log_speed(filename='<path-to-folder>/speed_log.csv'):
    download, upload, ping = measure_speed()
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(filename, 'a') as f:
        f.write(f"{timestamp},{download / (1024**2)},{upload / (1024**2)},{ping}\n")

def log_error(error):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open('<path-to-folder>/errors.txt', 'a') as f:
        f.write(f"{timestamp}: {error}\n")

if __name__ == "__main__":
    while True:
        try:
            log_speed()
        except Exception as e:
            log_error(e)
            time.sleep(1800)  # 30 minuter
            continue
        time.sleep(1800)  # 30 minuter


        