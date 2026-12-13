
#include <Servo.h>

Servo baseServo;
Servo shoulderServo;
Servo elbowServo;
Servo gripperServo;

const int BASE_PIN = 3;
const int SHOULDER_PIN = 5;
const int ELBOW_PIN = 6;
const int GRIPPER_PIN = 9;

bool commandReceived = false;

void setup() {
  Serial.begin(9600);

  baseServo.attach(BASE_PIN);
  shoulderServo.attach(SHOULDER_PIN);
  elbowServo.attach(ELBOW_PIN);
  gripperServo.attach(GRIPPER_PIN);

  // No automatic movement during startup.
  Serial.println("READY");
}

void loop() {
  if (Serial.available()) {
    String command = Serial.readStringUntil('\n');
    command.trim();

    if (command == "A" ||
        command == "B" ||
        command == "C") {

      Serial.println("ACK");

      // Movement will be added after
      // external servo power is available.
      Serial.println("DONE");
    }
    else {
      Serial.println("ERROR:INVALID_COMMAND");
    }
  }
}

