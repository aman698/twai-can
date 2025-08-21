#include <Arduino.h>
#include "driver/twai.h"

// Use chosen free pins
#define TX_GPIO 10   // ESP32-S3 GPIO10 -> VP230 TXD (D)
#define RX_GPIO 11   // ESP32-S3 GPIO11 <- VP230 RXD (R)

void setup() {
  Serial.begin(115200);

  twai_general_config_t g_config = TWAI_GENERAL_CONFIG_DEFAULT((gpio_num_t)TX_GPIO, (gpio_num_t)RX_GPIO, TWAI_MODE_NORMAL);
  twai_timing_config_t t_config = TWAI_TIMING_CONFIG_500KBITS();   // CAN speed
  twai_filter_config_t f_config = TWAI_FILTER_CONFIG_ACCEPT_ALL();

  if (twai_driver_install(&g_config, &t_config, &f_config) == ESP_OK && twai_start() == ESP_OK) {
    Serial.println("CAN sender started (500 kbps)");
  } else {
    Serial.println("CAN init failed");
    while (1) delay(1000);
  }
}

void loop() {
  twai_message_t msg;
  msg.identifier = 0x321;    // CAN ID
  msg.extd = 0;              // Standard ID
  msg.rtr = 0;               // Data frame
  msg.data_length_code = 8;
  for (int i = 0; i < 8; i++) msg.data[i] = i + 1;  // 01..08

  if (twai_transmit(&msg, pdMS_TO_TICKS(1000)) == ESP_OK) {
    Serial.println("Dummy CAN frame sent");
  } else {
    Serial.println("Send failed");
  }
  delay(1000);
}
