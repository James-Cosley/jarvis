Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = "C:\Users\jimco\.vscode\AI"
WshShell.Run """C:\Users\jimco\.vscode\.venv\Scripts\python.exe"" jarvis_chromebook.py", 0, False
WScript.Sleep 2000
WshShell.Run """C:\Users\jimco\.vscode\AI\ngrok.exe"" http --url=https://hypnotist-dime-reaffirm.ngrok-free.dev 8080", 0, False
