import subprocess

url = "https://ead.ouromoderno.com.br"
chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

subprocess.Popen([chrome_path, f"--app={url}", "--incognito", "--start-maximized"])