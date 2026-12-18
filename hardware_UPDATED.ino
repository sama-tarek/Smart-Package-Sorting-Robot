
#include <Servo.h>
#include <EEPROM.h>

// ==========================================
// SERVO PINS
// ==========================================

Servo baseServo;
Servo shoulderServo;
Servo elbowServo;
Servo gripperServo;

const int BASE_PIN = 3;
const int SHOULDER_PIN = 5;
const int ELBOW_PIN = 6;
const int GRIPPER_PIN = 9;

// ==========================================
// ANGLE SETTINGS
// ==========================================

const int MIN_ANGLE = 0;
const int MAX_ANGLE = 250;

// SG90 physical angle limit
const int PHYSICAL_MAX = 180;

const int MOVE_DELAY = 15;

// ==========================================
// GRIPPER SETTINGS
// ==========================================

// Adjust these if your gripper moves in the opposite direction.
const int GRIPPER_OPEN = 100;
const int GRIPPER_CLOSED = 20;

// ==========================================
// CURRENT POSITIONS
// ==========================================

int baseAngle = 90;
int shoulderAngle = 90;
int elbowAngle = 90;
int gripperAngle = 90;

bool isMoving = false;
bool stopRequested = false;

// ==========================================
// POSE STRUCTURE
// ==========================================

struct Pose {
  int base;
  int shoulder;
  int elbow;
  int gripper;
  byte valid;
};

// ==========================================
// EEPROM ADDRESSES
// ==========================================

const int PICK_ADDRESS = 0;
const int LIFT_ADDRESS = sizeof(Pose);
const int A_ADDRESS = sizeof(Pose) * 2;
const int B_ADDRESS = sizeof(Pose) * 3;
const int C_ADDRESS = sizeof(Pose) * 4;

// ==========================================
// YOUR DEFAULT SAVED POSITIONS
// ==========================================

// BASE, SHOULDER, ELBOW, GRIPPER

Pose defaultPick = {180, 10, 180, 20, 123};
Pose defaultLift = {180, 180, 50, 20, 123};

Pose defaultA = {140, 40, 150, 100, 123};
Pose defaultB = {70, 40, 140, 100, 123};
Pose defaultC = {0, 40, 150, 100, 123};

// ==========================================
// VALIDATION
// ==========================================

bool validAngle(int angle) {
  return angle >= MIN_ANGLE && angle <= MAX_ANGLE;
}

bool validPose(Pose p) {
  return p.valid == 123 &&
         validAngle(p.base) &&
         validAngle(p.shoulder) &&
         validAngle(p.elbow) &&
         validAngle(p.gripper);
}

int physicalAngle(int angle) {
  return constrain(angle, 0, PHYSICAL_MAX);
}

// ==========================================
// EEPROM INITIALIZATION
// Only fills positions that are not saved.
// ==========================================

void initializePositions() {
  Pose p;

  EEPROM.get(PICK_ADDRESS, p);
  if (!validPose(p)) EEPROM.put(PICK_ADDRESS, defaultPick);

  EEPROM.get(LIFT_ADDRESS, p);
  if (!validPose(p)) EEPROM.put(LIFT_ADDRESS, defaultLift);

  EEPROM.get(A_ADDRESS, p);
  if (!validPose(p)) EEPROM.put(A_ADDRESS, defaultA);

  EEPROM.get(B_ADDRESS, p);
  if (!validPose(p)) EEPROM.put(B_ADDRESS, defaultB);

  EEPROM.get(C_ADDRESS, p);
  if (!validPose(p)) EEPROM.put(C_ADDRESS, defaultC);
}

// ==========================================
// SAVE POSITION
// ==========================================

void savePose(int address) {
  Pose p;

  p.base = baseAngle;
  p.shoulder = shoulderAngle;
  p.elbow = elbowAngle;
  p.gripper = gripperAngle;
  p.valid = 123;

  EEPROM.put(address, p);

  Serial.println("POSE SAVED SUCCESSFULLY");
}

// ==========================================
// LOAD POSITION
// ==========================================

bool loadPose(int address, Pose &p) {
  EEPROM.get(address, p);
  return validPose(p);
}

// ==========================================
// SHOW SAVED POSITIONS
// ==========================================

void showPose(const char* name, int address) {
  Pose p;

  Serial.println("----------------------");
  Serial.println(name);

  if (!loadPose(address, p)) {
    Serial.println("NOT SAVED OR INVALID");
    return;
  }

  Serial.print("BASE: ");
  Serial.println(p.base);

  Serial.print("SHOULDER: ");
  Serial.println(p.shoulder);

  Serial.print("ELBOW: ");
  Serial.println(p.elbow);

  Serial.print("GRIPPER: ");
  Serial.println(p.gripper);
}

// ==========================================
// CHECK STOP COMMAND
// ==========================================

void checkStop() {
  while (Serial.available()) {
    String command = Serial.readStringUntil('\n');
    command.trim();
    command.toUpperCase();

    if (command == "STOP") {
      stopRequested = true;
      Serial.println("STOP REQUESTED");
    }
  }
}

// ==========================================
// SMOOTH SINGLE SERVO MOVEMENT
// ==========================================

bool moveServoSmooth(
  Servo &servo,
  int &currentAngle,
  int targetAngle
) {
  if (!validAngle(targetAngle)) {
    Serial.println("INVALID ANGLE");
    return false;
  }

  while (currentAngle != targetAngle) {
    checkStop();

    if (stopRequested) return false;

    if (currentAngle < targetAngle) {
      currentAngle++;
    } else {
      currentAngle--;
    }

    servo.write(physicalAngle(currentAngle));
    delay(MOVE_DELAY);
  }

  return true;
}

// ==========================================
// MOVE ALL SERVOS TO A POSITION
// ==========================================

bool movePose(Pose target) {
  if (!validPose(target)) {
    Serial.println("INVALID POSITION");
    return false;
  }

  int startBase = baseAngle;
  int startShoulder = shoulderAngle;
  int startElbow = elbowAngle;
  int startGripper = gripperAngle;

  int steps = max(
    max(abs(target.base - startBase),
        abs(target.shoulder - startShoulder)),
    max(abs(target.elbow - startElbow),
        abs(target.gripper - startGripper))
  );

  if (steps == 0) return true;

  for (int i = 1; i <= steps; i++) {
    checkStop();

    if (stopRequested) return false;

    baseAngle = startBase +
      (long)(target.base - startBase) * i / steps;

    shoulderAngle = startShoulder +
      (long)(target.shoulder - startShoulder) * i / steps;

    elbowAngle = startElbow +
      (long)(target.elbow - startElbow) * i / steps;

    gripperAngle = startGripper +
      (long)(target.gripper - startGripper) * i / steps;

    baseServo.write(physicalAngle(baseAngle));
    shoulderServo.write(physicalAngle(shoulderAngle));
    elbowServo.write(physicalAngle(elbowAngle));
    gripperServo.write(physicalAngle(gripperAngle));

    delay(MOVE_DELAY);
  }

  return true;
}

// ==========================================
// GOTO POSITION
// ==========================================

void gotoPose(int address, const char* name) {
  Pose p;

  if (!loadPose(address, p)) {
    Serial.println("POSITION NOT SAVED");
    return;
  }

  Serial.print("MOVING TO ");
  Serial.println(name);

  movePose(p);
}

// ==========================================
// AUTOMATIC SORTING
// ==========================================

void testSorting(int boxAddress, const char* boxName) {

  Pose pick;
  Pose lift;
  Pose box;

  if (!loadPose(PICK_ADDRESS, pick)) {
    Serial.println("PICK POSITION MISSING");
    return;
  }

  if (!loadPose(LIFT_ADDRESS, lift)) {
    Serial.println("LIFT POSITION MISSING");
    return;
  }

  if (!loadPose(boxAddress, box)) {
    Serial.println("BOX POSITION MISSING");
    return;
  }

  isMoving = true;
  stopRequested = false;

  Serial.println("======================");
  Serial.print("STARTING SORT: ");
  Serial.println(boxName);
  Serial.println("======================");

  bool success = true;

  // STEP 1: OPEN GRIPPER

  Serial.println("1. OPENING GRIPPER");

  success = moveServoSmooth(
    gripperServo,
    gripperAngle,
    GRIPPER_OPEN
  );

  if (!success) goto finished;

  delay(500);

  // STEP 2: MOVE TO PICKUP

  Serial.println("2. MOVING TO PICKUP");

  pick.gripper = GRIPPER_OPEN;

  success = movePose(pick);

  if (!success) goto finished;

  delay(500);

  // STEP 3: CLOSE GRIPPER AND GRAB

  Serial.println("3. GRABBING PACKAGE");

  success = moveServoSmooth(
    gripperServo,
    gripperAngle,
    GRIPPER_CLOSED
  );

  if (!success) goto finished;

  delay(500);

  // STEP 4: LIFT PACKAGE

  Serial.println("4. LIFTING PACKAGE");

  lift.gripper = GRIPPER_CLOSED;

  success = movePose(lift);

  if (!success) goto finished;

  delay(500);

  // STEP 5: MOVE TO DESTINATION

  Serial.print("5. MOVING TO ");
  Serial.println(boxName);

  box.gripper = GRIPPER_CLOSED;

  success = movePose(box);

  if (!success) goto finished;

  delay(500);

  // STEP 6: OPEN GRIPPER AT DESTINATION

  Serial.println("6. OPENING GRIPPER AT DESTINATION");

  success = moveServoSmooth(
    gripperServo,
    gripperAngle,
    GRIPPER_OPEN
  );

  if (!success) goto finished;

  delay(700);

  // STEP 7: RETURN TO LIFT POSITION

  Serial.println("7. RETURNING TO LIFT");

  lift.gripper = GRIPPER_OPEN;

  success = movePose(lift);

  if (!success) goto finished;

  delay(500);

  // STEP 8: RETURN TO PICKUP

  Serial.println("8. RETURNING TO PICKUP");

  pick.gripper = GRIPPER_OPEN;

  success = movePose(pick);

  if (!success) goto finished;

  Serial.println("======================");
  Serial.println("SORTING COMPLETED!");
  Serial.println("======================");

finished:

  if (stopRequested) {
    Serial.println("SORTING STOPPED");
  }

  isMoving = false;
  stopRequested = false;
}

// ==========================================
// COMMAND HANDLER
// ==========================================

void handleCommand(String command) {

  command.trim();
  command.toUpperCase();

  if (command.length() == 0) return;

  if (isMoving) {
    Serial.println("ARM BUSY");
    return;
  }

  // BASE
  if (command.startsWith("BASE ")) {
    int angle = command.substring(5).toInt();

    if (!validAngle(angle)) {
      Serial.println("BASE RANGE: 0-250");
      return;
    }

    moveServoSmooth(baseServo, baseAngle, angle);
    Serial.println("BASE DONE");
  }

  // SHOULDER
  else if (command.startsWith("SHOULDER ")) {
    int angle = command.substring(9).toInt();

    if (!validAngle(angle)) {
      Serial.println("SHOULDER RANGE: 0-250");
      return;
    }

    moveServoSmooth(shoulderServo, shoulderAngle, angle);
    Serial.println("SHOULDER DONE");
  }

  // ELBOW
  else if (command.startsWith("ELBOW ")) {
    int angle = command.substring(6).toInt();

    if (!validAngle(angle)) {
      Serial.println("ELBOW RANGE: 0-250");
      return;
    }

    moveServoSmooth(elbowServo, elbowAngle, angle);
    Serial.println("ELBOW DONE");
  }

  // GRIPPER
  else if (command.startsWith("GRIPPER ")) {
    int angle = command.substring(8).toInt();

    if (!validAngle(angle)) {
      Serial.println("GRIPPER RANGE: 0-250");
      return;
    }

    moveServoSmooth(gripperServo, gripperAngle, angle);
    Serial.println("GRIPPER DONE");
  }

  // SAVE POSITIONS
  else if (command == "SAVE PICK") {
    savePose(PICK_ADDRESS);
  }

  else if (command == "SAVE LIFT") {
    savePose(LIFT_ADDRESS);
  }

  else if (command == "SAVE A") {
    savePose(A_ADDRESS);
  }

  else if (command == "SAVE B") {
    savePose(B_ADDRESS);
  }

  else if (command == "SAVE C") {
    savePose(C_ADDRESS);
  }

  // SHOW POSITIONS
  else if (command == "SHOW SAVED") {
    showPose("PICK", PICK_ADDRESS);
    showPose("LIFT", LIFT_ADDRESS);
    showPose("BOX A", A_ADDRESS);
    showPose("BOX B", B_ADDRESS);
    showPose("BOX C", C_ADDRESS);
  }

  // GOTO POSITIONS
  else if (command == "GOTO PICK") {
    gotoPose(PICK_ADDRESS, "PICK");
  }

  else if (command == "GOTO LIFT") {
    gotoPose(LIFT_ADDRESS, "LIFT");
  }

  else if (command == "GOTO A") {
    gotoPose(A_ADDRESS, "BOX A");
  }

  else if (command == "GOTO B") {
    gotoPose(B_ADDRESS, "BOX B");
  }

  else if (command == "GOTO C") {
    gotoPose(C_ADDRESS, "BOX C");
  }

  // AUTOMATIC SORTING
  else if (command == "TEST A") {
    testSorting(A_ADDRESS, "BOX A");
  }

  else if (command == "TEST B") {
    testSorting(B_ADDRESS, "BOX B");
  }

  else if (command == "TEST C") {
    testSorting(C_ADDRESS, "BOX C");
  }

  // STATUS
  else if (command == "STATUS") {
    Serial.print("BASE: ");
    Serial.println(baseAngle);

    Serial.print("SHOULDER: ");
    Serial.println(shoulderAngle);

    Serial.print("ELBOW: ");
    Serial.println(elbowAngle);

    Serial.print("GRIPPER: ");
    Serial.println(gripperAngle);
  }

  else {
    Serial.println("UNKNOWN COMMAND");
  }
}

// ==========================================
// SETUP
// ==========================================

void setup() {

  Serial.begin(9600);
  Serial.setTimeout(50);

  initializePositions();

  baseServo.attach(BASE_PIN);
  shoulderServo.attach(SHOULDER_PIN);
  elbowServo.attach(ELBOW_PIN);
  gripperServo.attach(GRIPPER_PIN);

  baseServo.write(90);
  shoulderServo.write(90);
  elbowServo.write(90);
  gripperServo.write(90);

  Serial.println("======================");
  Serial.println("ROBOTIC ARM READY");
  Serial.println("GRIPPER OPEN: 100");
  Serial.println("GRIPPER CLOSED: 20");
  Serial.println("TEST A / TEST B / TEST C");
  Serial.println("======================");
}

// ==========================================
// MAIN LOOP
// ==========================================

void loop() {

  if (Serial.available()) {
    String command = Serial.readStringUntil('\n');
    handleCommand(command);
  }
}
