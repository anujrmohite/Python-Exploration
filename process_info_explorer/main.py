import psutil
psutil.pids()

for p in psutil.process_iter():
    info = psutil.Process(p.pid)
    print(info.pid)

