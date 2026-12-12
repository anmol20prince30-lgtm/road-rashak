# Hardware and Planning Budget

All INR figures are planning estimates, not supplier quotations. Prices vary by revision, vendor, import duty and accessories.

## 1. Compute

| Tier | Hardware | Use |
|---|---|---|
| Zero spend | Existing laptop + webcam/recorded CCTV | First model and API proof |
| Low-cost edge | Raspberry Pi 5 + supported AI HAT+ | Single-stream compatible inference |
| Heavier edge | Jetson Orin Nano Super | More demanding vision / multi-stream tests |
| Sensor controller | ESP32 / ESP32-S3 | IMU, GNSS UART, buttons, buzzer and modem I/O |

Pi AI HAT+ is offered in 13 TOPS and 26 TOPS variants. NVIDIA lists Jetson Orin Nano Super at 67 INT8 TOPS with 8 GB memory. TOPS are not an FPS guarantee: benchmark chosen models, image size, camera count, thermal enclosure and power supply.

## 2. Vehicle crash/SOS node

| Part | Purpose | Planning estimate |
|---|---|---:|
| ESP32 development board | Sensor controller | ₹300–₹700 |
| MPU6050 breakout | Six-axis IMU for bench prototype | ₹150–₹400 |
| GNSS receiver + antenna | Position, speed and time | ₹500–₹1,500 |
| 4G LTE modem + antennas | Data and supported SMS fallback | ₹2,000–₹5,000 |
| Buttons, buzzer, LEDs, wiring | SOS, cancel and local feedback | ₹300–₹800 |
| DC-DC, fuse and protection | Stable power | ₹500–₹1,500 |
| Enclosure / mounting | Mechanical protection | ₹800–₹2,500 |

Expected student demonstrator budget: approximately ₹4,000–₹9,000 excluding vehicle installation and certified automotive parts. MPU6050 by itself is not a crash detector; sensor fusion and benign-event testing are mandatory.

## 3. Roadside AI node

| Part | Planning estimate |
|---|---:|
| Raspberry Pi 5, supply, cooling and storage | ₹10,000–₹16,000 |
| AI HAT+ | ₹8,000–₹15,000 |
| Camera, enclosure and mounting | ₹2,000–₹5,000+ |

A single Pi roadside demonstrator may land around ₹20,000–₹35,000 before CCTV/NVR, backhaul, installation and power resilience.

## 4. Cameras and sensors

- Use authorised existing RTSP/ONVIF CCTV where possible.
- Fixed geometry and adequate pixel density matter for rider and plate evidence.
- Use an 850 nm IR camera for night-capable driver monitoring.
- Use automotive corner radar for production blind-spot detection; ultrasonic is not a highway blind-spot sensor.
- Use calibrated electrochemical fuel-cell breath instrumentation for serious sobriety engineering. MQ-3 is bench-only.
- Add surge protection, fuse, reverse-polarity and load-dump protection, enclosure and thermal monitoring for vehicle/roadside installations.

## 5. Buy in this order

1. Prove event flow with laptop, test video and phone.
2. Add ESP32 + IMU + GNSS to validate offline SOS.
3. Add Pi 5 only if measured inference throughput requires it.
4. Choose accelerator based on benchmark and camera count.
5. Buy radar, certified breath instrumentation, vehicle-grade telematics and signal gateway only with a written pilot specification and qualified engineering support.
