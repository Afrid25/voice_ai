import os
import subprocess
import pyautogui
import screen_brightness_control as sbc
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
import webbrowser
import json

# Windows-specific actions
def open_chrome():
    try:
        subprocess.run(['start', 'chrome'], shell=True)
        return "Chrome opened successfully."
    except Exception as e:
        return f"Failed to open Chrome: {str(e)}"

def open_facebook():
    webbrowser.open("https://www.facebook.com")
    return "Facebook opened in browser."

def open_notepad():
    subprocess.run(['notepad.exe'])
    return "Notepad opened."

def open_vs_code():
    try:
        subprocess.run(['code'])
        return "VS Code opened."
    except Exception as e:
        return f"Failed to open VS Code: {str(e)}"

def open_folder(folder_name):
    folders = {
        'desktop': os.path.join(os.path.expanduser('~'), 'Desktop'),
        'downloads': os.path.join(os.path.expanduser('~'), 'Downloads'),
        'documents': os.path.join(os.path.expanduser('~'), 'Documents')
    }
    if folder_name.lower() in folders:
        os.startfile(folders[folder_name.lower()])
        return f"{folder_name.capitalize()} folder opened."
    else:
        return f"Folder {folder_name} not recognized."

def browser_search(query):
    webbrowser.open(f"https://www.google.com/search?q={query}")
    return f"Searched for {query} in browser."

def play_pause_media():
    pyautogui.press('playpause')
    return "Media play/pause toggled."

def volume_up():
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    current = volume.GetMasterVolumeLevelScalar()
    volume.SetMasterVolumeLevelScalar(min(1.0, current + 0.1), None)
    return "Volume increased."

def volume_down():
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    current = volume.GetMasterVolumeLevelScalar()
    volume.SetMasterVolumeLevelScalar(max(0.0, current - 0.1), None)
    return "Volume decreased."

def brightness_up():
    current = sbc.get_brightness()
    sbc.set_brightness(min(100, current[0] + 10))
    return "Brightness increased."

def brightness_down():
    current = sbc.get_brightness()
    sbc.set_brightness(max(0, current[0] - 10))
    return "Brightness decreased."

def mouse_move(x, y):
    pyautogui.moveTo(x, y)
    return f"Mouse moved to ({x}, {y})."

def mouse_click():
    pyautogui.click()
    return "Mouse clicked."

def keyboard_type(text):
    pyautogui.typewrite(text)
    return f"Typed: {text}"

def shutdown():
    os.system("shutdown /s /t 1")
    return "Shutting down..."

def restart():
    os.system("shutdown /r /t 1")
    return "Restarting..."

def lock():
    os.system("rundll32.exe user32.dll,LockWorkStation")
    return "Screen locked."

def scroll_facebook():
    # Assuming Facebook is open, scroll down
    pyautogui.scroll(-500)
    return "Scrolled Facebook feed."

def open_youtube():
    webbrowser.open("https://www.youtube.com")
    return "YouTube opened."

def open_whatsapp_web():
    webbrowser.open("https://web.whatsapp.com")
    return "WhatsApp Web opened."

# Mobile actions (to be sent back as commands)
def call_contact(name):
    # This would need integration with phone's contact app, for now just return message
    return f"Calling {name} on phone."

# Execute action by name
def execute_action(action_name, params=None):
    actions = {
        'open_chrome': open_chrome,
        'open_facebook': open_facebook,
        'open_notepad': open_notepad,
        'open_vs_code': open_vs_code,
        'open_folder': open_folder,
        'browser_search': browser_search,
        'play_pause_media': play_pause_media,
        'volume_up': volume_up,
        'volume_down': volume_down,
        'brightness_up': brightness_up,
        'brightness_down': brightness_down,
        'mouse_move': lambda: mouse_move(params['x'], params['y']) if params else "Params needed",
        'mouse_click': mouse_click,
        'keyboard_type': lambda: keyboard_type(params['text']) if params else "Params needed",
        'shutdown': shutdown,
        'restart': restart,
        'lock': lock,
        'scroll_facebook': scroll_facebook,
        'open_youtube': open_youtube,
        'open_whatsapp_web': open_whatsapp_web,
        'call_contact': lambda: call_contact(params['name']) if params else "Params needed"
    }
    if action_name in actions:
        if params:
            return actions[action_name](**params)
        else:
            return actions[action_name]()
    else:
        return "Action not found."
