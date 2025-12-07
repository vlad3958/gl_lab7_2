import re

# Берём только строки с интервалом и скоростью
REGEXP = r'\[\s*\d+\]\s*\d+\.\d+-\d+\.\d+\s*sec\s*\d+\.\d+\s*[KMG]?Bytes\s*\d+\.\d+\s*[KMG]?bits/sec'

def parse_output(text: str):
    """
    Возвращает список строк iperf, подходящих под регулярку.
    """
    return re.findall(REGEXP, text)
