import speech_recognition as sr
import pyautogui
import time
import logging
import threading

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("voice_scroll.log"),
        logging.StreamHandler()
    ]
)

def listen_for_command():

    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 300
    recognizer.dynamic_energy_threshold = True

    with sr.Microphone() as source:
        logging.info("Listening... 🎤")
        audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio).lower()
            logging.info(f"You said: {command}")
            return command

        except sr.WaitTimeoutError:
            logging.warning("Listening timed out (no speech detected).")
            return ""
        except sr.UnknownValueError:
            logging.warning("Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            logging.error("Speech Recognition service is down.")
            return ""


auto_scrolling = False
scroll_speed = 1  # default

def auto_scroll():
    global auto_scrolling
    while auto_scrolling:
        pyautogui.scroll(-scroll_speed)
        time.sleep(0.3)


def main():

    global auto_scrolling, scroll_speed
    logging.info("Starting voice-controlled scrolling...")
    time.sleep(2)

    while True:

        command = listen_for_command()

        if not command:
            continue

        if "scroll down" in command:
            pyautogui.scroll(-20)
        elif "scroll up" in command:
            pyautogui.scroll(20)

        elif "auto" in command:
            if not auto_scrolling:
                auto_scrolling = True
                threading.Thread(target=auto_scroll, daemon=True).start()
                logging.info("Auto-scrolling started.")

        elif "stop" in command:
            auto_scrolling = False
            scroll_speed = 1
            logging.info("Auto-scrolling stopped.")

        elif "faster" in command:
            scroll_speed = min(scroll_speed + 5, 100)  # limit max speed
            logging.info(f"Scroll speed increased to {scroll_speed}.")

        elif "slower" in command:
            scroll_speed = max(scroll_speed - 5, 1)  # limit min speed
            logging.info(f"Scroll speed decreased to {scroll_speed}.")

        elif "exit" in command:
            logging.info("Exiting program.")
            auto_scrolling = False
            break


if __name__ == "__main__":
    main()