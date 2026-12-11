import os
import re
import time
import pyautogui
import pyperclip

# EMERGENCY STOP: Push mouse hard into ANY CORNER of the screen to stop
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.2

# Automatically detect whether your folder is named 'image' or 'images'
if os.path.exists("image"):
    IMG_DIR = "image"
elif os.path.exists("images"):
    IMG_DIR = "images"
else:
    IMG_DIR = "."

def get_img(filename):
    return os.path.join(IMG_DIR, filename)

def dismiss_x():
    """Clicks 'X' popup if one is blocking the screen."""
    try:
        x_path = get_img("close_x.png")
        if os.path.exists(x_path):
            x_loc = pyautogui.locateCenterOnScreen(x_path, confidence=0.65, grayscale=True)
            if x_loc:
                pyautogui.click(x_loc.x, x_loc.y)
                time.sleep(0.3)
    except Exception:
        pass

def wait_and_smash_button(img_name, timeout=30):
    """Waits until button appears on screen, then instantly moves and clicks it."""
    img_path = get_img(img_name)
    if not os.path.exists(img_path):
        print(f"[ERROR] Missing file: '{img_path}' does not exist inside your '{IMG_DIR}' folder!")
        return False

    print(f"[*] Looking for [{img_name}] on screen...")
    start = time.time()
    
    while time.time() - start < timeout:
        dismiss_x()
        try:
            btn = pyautogui.locateCenterOnScreen(img_path, confidence=0.6, grayscale=True)
            if btn:
                print(f"[🔥] FOUND {img_name}! Tapping button at ({btn.x}, {btn.y})...")
                pyautogui.moveTo(btn.x, btn.y, duration=0.2)
                pyautogui.click()
                return True
        except Exception:
            pass
        time.sleep(0.3)

    print(f"[!] Warning: Timed out waiting for {img_name}")
    return False

def run_upfiles_download_sequence():
    """Executes the exact 4-step click flow on UpFiles."""
    time.sleep(2)
    dismiss_x()

    # Step 1: Free Download
    wait_and_smash_button("free_download.png", timeout=20)
    time.sleep(1.5)
    dismiss_x()

    # Step 2: Click here to continue
    wait_and_smash_button("continue.png", timeout=20)

    # Step 3: Wait 5 seconds
    print("[⏳] Waiting 5 seconds for Download button to appear...")
    time.sleep(5)
    dismiss_x()

    # Step 4: Click the Cloud Download button
    wait_and_smash_button("cloud_download.png", timeout=20)
    time.sleep(1.5)
    dismiss_x()

    # Step 5: Wait until Start Download is visible on screen, then tap it
    print("[👀] Waiting until 'Start Download' is visible on screen...")
    wait_and_smash_button("start_download.png", timeout=30)
    
    print("[✔] Start Download clicked! Waiting 4s for browser to start the file...")
    time.sleep(4)

def process_active_tab():
    """Reads links from active forum tab, downloads them, and closes both tabs."""
    print("\n" + "="*50)
    print("[*] Reading links from current tab...")

    # Grab text from the current page
    pyautogui.click()
    time.sleep(0.1)
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.2)
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.2)
    pyautogui.click()  # deselect text

    page_text = pyperclip.paste()
    # Matches both upfiles.com and upfilesgo.com
    links = re.findall(r'https?://(?:www\.)?upfiles(?:go)?\.[a-z]+/[a-zA-Z0-9_\-]+', page_text)
    unique_links = list(dict.fromkeys(links))

    if not unique_links:
        print("[!] No UpFiles link found on this tab. Skipping tab...")
        return False

    print(f"[+] Found {len(unique_links)} UpFiles link(s) on this tab:")
    for l in unique_links:
        print(f"    -> {l}")

    # Process each link found in this topic
    for link in unique_links:
        print(f"\n[🚀] Opening UpFiles in NEW TAB: {link}")
        pyautogui.hotkey('ctrl', 't')
        time.sleep(0.5)
        
        pyperclip.copy(link)
        pyautogui.hotkey('ctrl', 'v')
        pyautogui.press('enter')

        # Run through the 4 buttons
        run_upfiles_download_sequence()

        # Close the UpFiles tab
        print("[❌] Closing UpFiles tab (Ctrl + W)...")
        pyautogui.hotkey('ctrl', 'w')
        time.sleep(1)

    # Close the forum tab where we copied the link
    print("[❌] Closing the forum tab where link was copied (Ctrl + W)...")
    pyautogui.hotkey('ctrl', 'w')
    time.sleep(1.5)
    
    return True

def main():
    print("=" * 55)
    print(f"USING IMAGES FOLDER: '{IMG_DIR}'")
    print("STARTING IN 4 SECONDS!")
    print("Click on your Brave window on the left!")
    print("EMERGENCY STOP: Move mouse into ANY CORNER of the screen.")
    print("=" * 55)

    for i in range(4, 0, -1):
        print(f"{i}...")
        time.sleep(1)

    while True:
        success = process_active_tab()
        if not success:
            print("\n[✔] Finished or reached a non-forum tab. Done!")
            break

if __name__ == "__main__":
    main()