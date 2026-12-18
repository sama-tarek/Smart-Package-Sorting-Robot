# 🤖 Smart Package Sorting Robot

**An Intelligent QR-Based Robotic Package Sorting System using Computer Vision, ROS 2, and Arduino.**

## 📌 Overview

Smart Package Sorting Robot is an intelligent automation system designed to identify, classify, and sort packages based on their assigned destinations using QR code recognition and robotic manipulation.

The system uses a camera to capture package images, detects and decodes QR codes using Computer Vision techniques, extracts package information, and determines the appropriate sorting destination.

Based on the classification result, the robotic arm is intended to pick up each package and place it in its corresponding sorting box.

The project combines Computer Vision, Robotics, and Embedded Systems to simulate an automated package sorting workflow.

## 🎯 Project Objectives

- Automate package identification and sorting.
- Use QR codes to store and retrieve package information.
- Apply Computer Vision for real-time QR code detection.
- Integrate robotic arm control using Arduino.
- Use ROS 2 for communication and robotic system integration.
- Demonstrate an intelligent logistics and warehouse automation application.

## ✨ Key Features

- **QR Code Detection:** Detect and decode package QR codes using OpenCV.
- **Package Identification:** Extract unique package IDs and destination information.
- **Destination Classification:** Automatically determine the correct sorting box.
- **Mobile Camera Integration:** Use an Android phone as a wireless camera through IP Webcam.
- **Robotic Manipulation:** Control a 4-DOF robotic arm equipped with a gripper.
- **Embedded Control:** Use Arduino Uno to control the robotic arm's servo motors.
- **ROS 2 Integration:** Support communication between the vision and robotic control components.

## 🏗️ System Architecture

The system follows a modular architecture consisting of the following stages:

1. **Image Acquisition:** Capture package images using a mobile phone camera over Wi-Fi.
2. **QR Detection:** Process camera frames and detect QR codes using OpenCV.
3. **Information Extraction:** Decode the QR code and extract package information in JSON format.
4. **Destination Decision:** Identify the destination and select the corresponding sorting box.
5. **Robot Control:** Send the sorting decision to the robotic control system.
6. **Package Sorting:** The robotic arm picks up the package and places it in the assigned box.

### System Workflow

```text
        Package Arrives
              |
              v
       Camera Captures Image
              |
              v
       QR Code Detection
              |
              v
       Decode QR Information
              |
              v
       Extract Package Data
              |
              v
      Destination Classification
              |
       +------+------+ 
       |      |      |
       v      v      v
     BOX_A  BOX_B  BOX_C
       |      |      |
       +------+------+ 
              |
              v
       Robot Control System
              |
              v
       Robotic Arm & Gripper
              |
              v
       Package Sorting
```

## 🧰 Technologies & Tools

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Computer Vision | OpenCV |
| QR Code Processing | OpenCV QR Code Detection |
| Robotics Middleware | ROS 2 |
| Microcontroller | Arduino Uno |
| Robot Control | Servo Motors, PySerial |
| Camera | Android IP Webcam |
| Development Environment | VS Code |
| Operating System | Ubuntu / Windows (development) |

### Module Description

| File / Folder | Description |
|---|---|
| `camera.py` | Handles camera connection and frame acquisition. |
| `qr_detection.py` | Detects and decodes QR codes from camera frames. |
| `decision.py` | Determines the appropriate sorting box based on package information. |
| `main.py` | Coordinates the Computer Vision workflow. |
| `robot_control.py` | Intended robotic arm control interface. |
| `qr_stickers/` | Contains QR code stickers for package identification. |
| `test/` | Contains testing scripts for the Computer Vision modules. |
| `Handover_Documentation.md` | Provides technical handover documentation. |

## 📦 QR Code Data Format

Each package QR code contains structured information in JSON format.

Example:

```json
{
    "package_id": "PKG001",
    "destination": "A"
}
```

The system reads the package information and maps the destination to the appropriate sorting box.

| Destination | Sorting Box |
|---|---|
| A | BOX_A |
| B | BOX_B |
| C | BOX_C |

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sama-tarek/Smart-Package-Sorting-Robot.git
```

```bash
cd Smart-Package-Sorting-Robot
```

### 2. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Activate it on Linux:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Camera Configuration

The project uses an Android phone as a wireless camera through the IP Webcam application.

- Connect the phone and computer to the same Wi-Fi network.
- Start the IP Webcam server on the phone.
- Copy the video stream URL.
- Update the camera URL in the camera configuration.

Example:

```python
camera_url = "http://YOUR_PHONE_IP:8080/video"
```

## ▶️ Running the Project

After completing the setup and camera configuration, run:

```bash
python main.py
```

The Computer Vision pipeline will:

1. Connect to the mobile camera.
2. Capture video frames.
3. Detect QR codes.
4. Extract package information.
5. Determine the destination box.
6. Pass the sorting decision to the next stage of the system.

## 🧪 Testing

The Computer Vision module includes tests for QR code detection.

Run the QR detection test using:

```bash
python test/test_qr_detection.py
```

The test environment is designed to verify QR detection and package information processing.

## 👥 Team Collaboration

The project is developed collaboratively using Git and GitHub.

Development branches are used to separate individual modules and allow team members to work independently.

Each module can be developed, tested, and integrated into the main system through GitHub.

## 🚧 Project Status

The project is being developed in multiple stages.

| Component | Status |
|---|---|
| Mobile Camera Integration | Completed |
| QR Code Detection | Completed |
| Package Information Extraction | Completed |
| Destination Classification | Completed |
| QR Sticker Generation | Prepared |
| Robotic Arm Control | Integration stage |
| ROS 2 Communication | Integration stage |
| Full System Integration | In progress |

## 🔮 Future Improvements

- Improve QR detection reliability under different lighting conditions.
- Enhance real-time processing performance.
- Integrate the complete Computer Vision pipeline with ROS 2.
- Improve robotic arm movement accuracy.
- Add error handling for invalid or unreadable QR codes.
- Expand the sorting system to support additional destinations.

## 📚 Documentation

For detailed information about the Computer Vision implementation, testing procedures, and module handover instructions, refer to:

- `Handover_Documentation.md`

## 👩‍💻 Contributors

Developed as a collaborative Robotics course project.

**Team:** 
```
1- Sama Tarek Abdelhamed
2- Jana Khaled ELsayed
3- Toqa Tamer Mohamed 
4- Jomana Sameh Samir
5- Habiba Mohamed Ibrahim
6- Hanin Khaled Mohey Eldin
7- Hanien Mohamed Soliman
8- Kenzy Mahmoud Mohamed 
9- Maria Atef Samy 
10- Nada Amr Ahmed Mohamed
```
---

**Smart Package Sorting Robot — Bringing Intelligence to Automated Package Sorting.** 🤖
