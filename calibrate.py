
import serial
import time
import json

# Arduino connection
PORT = "COM10"
BAUD_RATE = 9600

arduino = None

def connect():
    global arduino

    try:
        arduino = serial.Serial(PORT, BAUD_RATE, timeout=2)
        time.sleep(2)

        print("\nConnected to Arduino on", PORT)
        print("Arduino:", arduino.readline().decode(errors="ignore").strip())

    except serial.SerialException as e:
        print("\nConnection failed:", e)
        print("Check the Arduino COM port and close Serial Monitor.")
        raise SystemExit


def send_command(command):
    if arduino is None or not arduino.is_open:
        print("Arduino is not connected.")
        return

    arduino.write((command + "\n").encode())

    time.sleep(0.3)

    while arduino.in_waiting:
        response = arduino.readline().decode(errors="ignore").strip()
        if response:
            print("Arduino:", response)


def main():
    connect()

    print("\n========== ROBOTIC ARM CALIBRATION ==========")
    print("Commands:")
    print("1. BASE <offset>       Example: BASE 10")
    print("2. SHOULDER <angle>    Example: SHOULDER 90")
    print("3. ELBOW <angle>       Example: ELBOW 120")
    print("4. GRIPPER <angle>     Example: GRIPPER 100")
    print("5. SAVE PICK")
    print("6. SAVE LIFT")
    print("7. SAVE A")
    print("8. SAVE B")
    print("9. SHOW SAVED")
    print("10. STATUS")
    print("11. GOTO PICK")
    print("12. GOTO LIFT")
    print("13. GOTO A")
    print("14. GOTO B")
    print("15. TEST A")
    print("16. TEST B")
    print("17. STOP")
    print("18. EXIT")
    print("=============================================")

    try:
        while True:
            command = input("\nEnter command: ").strip().upper()

            if command == "EXIT":
                print("Disconnecting...")
                break

            if command:
                send_command(command)

    except KeyboardInterrupt:
        print("\nExiting calibration...")

    finally:
        if arduino and arduino.is_open:
            arduino.close()
            print("Arduino disconnected.")


if __name__ == "__main__":
    main()
