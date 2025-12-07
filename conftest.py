# conftest.py
import pytest
import paramiko
import subprocess
import time

server_ip = "192.168.0.216"
username = "vboxuser"
password = "root"

@pytest.fixture(scope="function")
def server():
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(server_ip, username=username, password=password)

    # убиваем старые iperf3 процессы
    ssh.exec_command("pkill iperf3")
    # запускаем сервер в фоне
    ssh.exec_command("nohup iperf3 -s -B 0.0.0.0 > /dev/null 2>&1 &")

    # ждём, пока сервер реально слушает порт
    for _ in range(15):
        stdin, stdout, stderr = ssh.exec_command("netstat -tuln | grep 5201")
        if stdout.read().decode().strip():
            break
        time.sleep(1)
    else:
        pytest.fail("iperf3 сервер не стартовал: порт 5201 не открыт!")

    yield ssh  # возвращаем ssh-сессию

    ssh.exec_command("pkill iperf3")
    ssh.close()


@pytest.fixture(scope="function")
def client(server):
    """Запуск iperf3 клиента локально"""
    process = subprocess.Popen(
        ["iperf3", "-c", server_ip],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    stdout, stderr = process.communicate()
    return stdout, stderr
