# TWAI-CAN Project

## Overview
This project demonstrates a complete TWAI (Two-Wire Automotive Interface) CAN bus implementation using ESP32-S3 microcontroller. It includes both sender and receiver functionality with ZLG USB-to-CAN adapter integration for real-world testing.

## 🎯 Project Features
- **TWAI CAN Bus Communication** using ESP32-S3 built-in TWAI controller
- **500 kbps CAN Bus Speed** with standard frame format
- **ZLG USB-to-CAN Adapter Integration** for PC connectivity
- **Dummy Data Sender** for testing CAN networks
- **Real-time Monitoring** via Serial output
- **PlatformIO** development environment

## 🛠️ Hardware Requirements

### ESP32-S3 Side
- **ESP32-S3 Development Board** (any variant with GPIO10/11 available)
- **VP230 CAN Transceiver** or similar (MCP2551, TJA1050)
- **120Ω Terminating Resistor** (for CAN bus ends)
- **Jumper Wires** for connections

### PC Side (ZLG USB-to-CAN)
- **ZLG USB-to-CAN Adapter** (Model: USBCAN-I/II or similar)
- **CANalyzer/CANoe** or **ZCANPRO** software for monitoring
- **USB Cable** for adapter connection

## 🔌 Hardware Connections

### ESP32-S3 to CAN Transceiver
```
ESP32-S3 GPIO10  → VP230 TXD (Pin 1)
ESP32-S3 GPIO11  → VP230 RXD (Pin 4)
ESP32-S3 3.3V    → VP230 VCC (Pin 3)
ESP32-S3 GND     → VP230 GND (Pin 2)
```

### CAN Bus Wiring
```
VP230 CANH (Pin 7) → CAN Bus High
VP230 CANL (Pin 6) → CAN Bus Low
```

### ZLG USB-to-CAN Adapter
```
Adapter CANH → CAN Bus High
Adapter CANL → CAN Bus Low
Adapter GND  → Common Ground
```

## 📋 Software Setup

### 1. PlatformIO Installation
```bash
# Install PlatformIO Core
pip install platformio

# Or install PlatformIO IDE extension in VSCode
```

### 2. Project Dependencies
The project uses built-in ESP-IDF TWAI driver - no additional libraries required.

### 3. Build and Upload
```bash
# Build project
pio run

# Upload to ESP32-S3
pio run --target upload

# Monitor serial output
pio device monitor --baud 115200
```

## 🔧 Configuration

### platformio.ini
```ini
[env:esp32-s3-devkitc-1]
platform = espressif32
board = esp32-s3-devkitc-1
framework = arduino
monitor_speed = 115200
```

### CAN Bus Parameters
- **Baud Rate**: 500 kbps
- **Mode**: Normal (not loopback)
- **Frame Format**: Standard (11-bit ID)
- **Filter**: Accept all frames

## 📊 Dummy Sender Code

The provided `main.cpp` implements a dummy CAN frame sender that:
- Transmits frames every 1 second
- Uses CAN ID `0x321`
- Sends 8 bytes of incremental data (01, 02, 03...08)
- Provides serial feedback for debugging

### Code Structure
```cpp
// Initialize TWAI driver
twai_driver_install(&g_config, &t_config, &f_config);
twai_start();

// Create and send message
twai_message_t msg;
msg.identifier = 0x321;
msg.data_length_code = 8;
// ... fill data ...
twai_transmit(&msg, timeout);
```

## 🖥️ ZLG USB-to-CAN Setup

### Windows Setup
1. Install ZLG USB-to-CAN drivers from official website
2. Connect adapter to PC via USB
3. Open **ZCANPRO** software
4. Configure:
   - **Baud Rate**: 500 kbps
   - **Mode**: Normal
   - **Termination**: Enabled (if needed)

## 🧪 Testing Procedure

### 1. Hardware Test
1. Connect ESP32-S3 to CAN transceiver
2. Connect ZLG adapter to same CAN bus
3. Add 120Ω resistors at both bus ends
4. Power up all devices

### 2. Software Test
1. Upload code to ESP32-S3
2. Open serial monitor (115200 baud)
3. Start ZCANPRO or candump
4. Verify frames with ID 0x321 appearing every second

### 3. Expected Output
**ESP32-S3 Serial:**
```
CAN sender started (500 kbps)
Dummy CAN frame sent
Dummy CAN frame sent
...
```

**ZCANPRO/Candump:**
```
  can0  321   [8]  01 02 03 04 05 06 07 08
  can0  321   [8]  01 02 03 04 05 06 07 08
```

## 📁 Project Structure
```
twai-can/
├── src/
│   └── main.cpp          # Main application code
├── include/
│   └── README
├── lib/
│   └── README
├── test/
│   └── README
├── platformio.ini        # PlatformIO configuration
├── .gitignore           # Git ignore file
└── README.md            # This file
```

