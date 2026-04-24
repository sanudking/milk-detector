#include <Arduino.h>

// Replace these with actual sensor reads in your hardware setup.
float readPH() { return 6.7; }
float readConductivity() { return 5.1; }
float readDensity() { return 1.031; }
float readTurbidity() { return 185.0; }
float readTemperature() { return 25.2; }
bool readIodineReaction() { return false; }

void setup() {
  Serial.begin(115200);
  delay(1000);
}

void loop() {
  float ph = readPH();
  float conductivity = readConductivity();
  float density = readDensity();
  float turbidity = readTurbidity();
  float temperature = readTemperature();
  bool iodine = readIodineReaction();

  Serial.print("{");
  Serial.print("\"ph\":");
  Serial.print(ph, 3);
  Serial.print(",\"conductivity\":");
  Serial.print(conductivity, 3);
  Serial.print(",\"density\":");
  Serial.print(density, 4);
  Serial.print(",\"turbidity\":");
  Serial.print(turbidity, 1);
  Serial.print(",\"temperature\":");
  Serial.print(temperature, 2);
  Serial.print(",\"iodine_reaction\":");
  Serial.print(iodine ? "true" : "false");
  Serial.print(",\"milk_type\":\"cow\"");
  Serial.println("}");

  delay(2000);
}
