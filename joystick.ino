#define VRX A0
#define VRY D5
#define SW  D6

void setup() {
  Serial.begin(9600);

  pinMode(VRY, INPUT);
  pinMode(SW, INPUT_PULLUP);
}

void loop() {
  int x = analogRead(VRX);      // 0–1023
  int y = digitalRead(VRY);     // digital threshold
  int sw = digitalRead(SW);

  if (x > 800) {
    Serial.println("JUMP");
  }
  else if (x < 200) {
    Serial.println("DUCK");
  }
  else if (sw == LOW) {
    Serial.println("JUMP");
  }
  else {
    Serial.println("NONE");
  }

  delay(50);
}
