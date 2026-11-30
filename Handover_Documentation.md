# Computer Vision Module – ROS 2 Handover Documentation

**Project:** QR-Based Robotic Package Sorting System  
**Module:** Computer Vision  
**Handover To:** ROS 2 & Robot Control Team

---

## 1. Handover Overview

The Computer Vision module has been implemented and tested independently.

Its main responsibility is to detect package QR codes, extract package information, validate the data, and determine the correct destination box.

The module is ready to be integrated into the ROS 2 architecture.

The ROS 2 and Arduino integration has not yet been implemented in this module.

## 2. Files Delivered

| File | Description |
|---|---|
| `camera.py` | Handles mobile camera connection and frame acquisition. |
| `qr_detection.py` | Detects and decodes QR codes and validates their data. |
| `decision.py` | Determines the destination box and prepares package data. |
| `main.py` | Runs and tests the complete Computer Vision pipeline. |
| `requirements.txt` | Contains the required Python dependencies. |
| `test/` | Contains the testing scripts. |
| `README.md` | Contains project setup and usage instructions. |

## 3. Computer Vision Workflow

The current workflow is:

1. Capture a frame from the mobile camera.
2. Detect and decode the QR code.
3. Parse the QR content as JSON.
4. Validate the package information.
5. Determine the destination box.
6. Prepare the package data.
7. Pass the prepared data to the robot control component.

## 4. Data Format

### QR Input

The QR code contains:

```json
{
    "package_id": "PKG001",
    "destination": "A"
}
```

### Computer Vision Output

The `prepare_package_data()` function returns:

```python
{
    "package_id": "PKG001",
    "destination": "A",
    "selected_box": "BOX_A"
}
```

### Destination Mapping

| Destination | Selected Box |
|---|---|
| A | BOX_A |
| B | BOX_B |
| C | BOX_C |

If the package information is invalid, `prepare_package_data()` returns `None`.

## 5. Suggested ROS 2 Integration Architecture

The following architecture is suggested for connecting the Computer Vision module to the robot:

```text
              Mobile Camera
                    |
                    v
             Camera Input Node
                    |
                    v
             QR Detection Node
                    |
                    v
                /qr_data
                    |
                    v
               Decision Node
                    |
                    v
              /package_data
                    |
                    v
             Robot Control Node
                    |
                    v
               Arduino Uno
                    |
                    v
              Servo Motors
```

The ROS 2 implementation should reuse the existing Python logic wherever possible instead of rewriting the QR detection and destination decision algorithms.

## 6. Suggested ROS 2 Topics

| Topic | Publisher | Subscriber | Suggested Message Type |
|---|---|---|---|
| `/camera/image_raw` | Camera Input Node | QR Detection Node | `sensor_msgs/msg/Image` |
| `/qr_data` | QR Detection Node | Decision Node | `custom_msgs/msg/PackageData` |
| `/package_data` | Decision Node | Robot Control Node | `custom_msgs/msg/PackageData` |
| `/robot_status` | Robot Control Node | Decision Node | `std_msgs/msg/String` |

The topic names and message types are proposed for integration and should be agreed upon by the team.

## 7. Custom ROS 2 Message

Suggested message file:

**PackageData.msg**

```text
string package_id
string destination
string selected_box
```

This message carries the package information from the Computer Vision and Decision components to the Robot Control Node.

## 8. Robot Control Responsibilities

The Robot Control component is responsible for:

- Receiving package information from `/package_data`.
- Reading the `selected_box` field.
- Determining the required robotic arm movement.
- Controlling the 4DOF robotic arm and gripper.
- Communicating with Arduino Uno.
- Publishing robot execution status.

Suggested status values:

| Status | Meaning |
|---|---|
| BUSY | The robot is processing a package. |
| DONE | The package has been sorted successfully. |
| ERROR | An error occurred during execution. |

## 9. Important Integration Requirement: Package State Management

The current Computer Vision implementation uses two states:

- `WAITING_FOR_PACKAGE`
- `PROCESSING_PACKAGE`

During testing, pressing the `D` key simulates the robot finishing its task.

**Important:** The `D` key is only a temporary testing mechanism. It must be replaced during ROS 2 integration.

Suggested integration workflow:

1. CV detects and validates a package.
2. Decision Node publishes `/package_data`.
3. Robot Control Node receives the package.
4. Robot Control publishes `BUSY`.
5. The robot performs the sorting operation.
6. Robot Control publishes `DONE` or `ERROR`.
7. The Decision/CV workflow becomes ready for the next package after receiving the appropriate status.

The team should agree on which node owns the package-processing state to avoid duplicate state management.

## 10. Testing Results

The following tests have been completed successfully:

- Camera connection and frame acquisition.
- QR detection and decoding.
- Valid and invalid QR data handling.
- Package ID validation.
- Destination validation.
- Destination box selection.
- Package data preparation.
- Consecutive package processing.
- Main Computer Vision pipeline execution.

The current implementation has been tested independently, without ROS 2 or Arduino communication.

## 11. Pending Tasks

- [ ] Create ROS 2 package and nodes.
- [ ] Integrate camera input with ROS 2.
- [ ] Integrate QR detection and decision logic.
- [ ] Define and build the custom message package.
- [ ] Implement `robot_control.py`.
- [ ] Establish Arduino serial communication.
- [ ] Implement servo movement and gripper control.
- [ ] Replace the temporary D-key mechanism with ROS 2 status communication.
- [ ] Test the complete system with the physical robotic arm.

---

## 12. Final Handover Notes

The Computer Vision module is implemented and independently tested.

The delivered Python files can be reused by the ROS 2 team.

The main integration task is to connect the prepared package data to the Robot Control Node through the agreed ROS 2 message interface.

**Computer Vision Output Example:**

```python
{
    "package_id": "PKG001",
    "destination": "A",
    "selected_box": "BOX_A"
}
```

This is the expected data structure to be transferred to the Robot Control component.