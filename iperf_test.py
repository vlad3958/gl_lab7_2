# iperf_test.py
import parser

def test_iperf3_client_connection(client):
    stdout, stderr = client

    # проверяем, что клиент не выдал ошибок
    assert stderr.strip() == "", f"Ошибка клиента: {stderr}"

    # парсим вывод
    intervals = parser.parse_output(stdout)
    assert len(intervals) > 0, "Парсер не нашел ни одного интервала!"

    first_line = intervals[0].split()
    transfer = float(first_line[4])
    bitrate = float(first_line[6])

    MIN_TRANSFER = 1
    MIN_BITRATE = 1

    assert transfer > MIN_TRANSFER, f"Transfer слишком низкий: {transfer}"
    assert bitrate > MIN_BITRATE, f"Bitrate слишком низкий: {bitrate}"
