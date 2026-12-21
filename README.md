<div align="center">

<img src="assets/header.svg" width="100%" alt="Zeyad Tantawy — AI Engineer · Embedded Linux · Robotics"/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/zeyad-tantawy-6a5859314/)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:zeyadtantawy1@gmail.com)
![Location](https://img.shields.io/badge/Cairo,_Egypt-2c5364?style=for-the-badge&logo=googlemaps&logoColor=white)

</div>

<br/>

<img src="assets/section-about-me.svg" width="100%" alt="About me"/>

<img src="assets/about.svg" width="100%" alt="Education: B.Sc. Computer Science (AI), MIU 2026. Diplomas: ROS 2 & Robotics, Embedded Linux; Embedded Systems program; Cisco Network Security. Experience: ML intern at Elevvo, Prodigy InfoTech, Codveda; Field Technical Support intern at EGPC."/>

<img src="assets/section-featured-projects.svg" width="100%" alt="Featured projects"/>

<table>
<tr>
<td width="50%" valign="top">

### 🤖 [Autonomous Navigation with Nav2](https://github.com/Zeyad-Tantawy1/ROS2-Autonomous-Navigation-Nav2)
<a href="https://github.com/Zeyad-Tantawy1/ROS2-Autonomous-Navigation-Nav2"><img src="https://raw.githubusercontent.com/Zeyad-Tantawy1/ROS2-Autonomous-Navigation-Nav2/main/docs/dashboard.png" width="100%"/></a>

Mapped a 20 × 12 m building with **SLAM Toolbox**, then drove to goals with **Nav2 + AMCL** (3/3 reached). Built a live **Tkinter + Matplotlib dashboard**: map, path, velocities, and sending/cancelling Nav2 goals.

`ROS 2 Jazzy` `Nav2` `SLAM Toolbox` `Gazebo Harmonic` `Python`

</td>
<td width="50%" valign="top">

### 🛞 [LiDAR Obstacle Avoidance Robot](https://github.com/Zeyad-Tantawy1/ROS2-LiDAR-Obstacle-Avoidance-Robot)
<a href="https://github.com/Zeyad-Tantawy1/ROS2-LiDAR-Obstacle-Avoidance-Robot"><img src="https://raw.githubusercontent.com/Zeyad-Tantawy1/ROS2-LiDAR-Obstacle-Avoidance-Robot/main/docs/autonomous_run.gif" width="100%"/></a>

Differential-drive robot with a 360° LiDAR, modelled in **URDF/Xacro**, avoiding obstacles on its own. Wheel slip made odometry under-report turns by 8–12%; with sphere wheel collisions it stays within 0.28 m / 3° over 18 m.

`ROS 2` `Gazebo Harmonic` `URDF/Xacro` `ros_gz_bridge`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🌡️ [IoT Monitoring — Yocto + Qt6](https://github.com/Zeyad-Tantawy1/IoT-Temperature-Monitoring-Yocto-Qt)
<a href="https://github.com/Zeyad-Tantawy1/IoT-Temperature-Monitoring-Yocto-Qt"><img src="https://raw.githubusercontent.com/Zeyad-Tantawy1/IoT-Temperature-Monitoring-Yocto-Qt/main/docs/demo.gif" width="100%"/></a>

C++ client in a **custom Yocto image on QEMU**, Qt6 server with live value, LED and history chart. TCP **and** UDP through abstract `Socket` / `Channel` classes.

`C++17` `Yocto` `QEMU` `Qt6` `Sockets`

</td>
<td width="50%" valign="top">

### 🚗 [Vehicle Fault Detection & Logging](https://github.com/Zeyad-Tantawy1/Vehicle-Fault-Detection-Logging-System)

Two **ATmega32 ECUs**: the Control ECU reads an ultrasonic sensor and an LM35, drives two power windows with PWM and logs fault codes (**DTC P001 / P002**) in an **I2C EEPROM**. The HMI ECU shows a keypad menu on an LCD. They talk over a **checksummed UART protocol**. Tested headless on **simavr**, which exposed and helped fix a timer bug.

`Embedded C` `AVR` `UART` `I2C` `PWM` `Proteus` `simavr`

### 🚪 [Smart Door Recognition](https://github.com/Zeyad-Tantawy1/Smart-Door-Recognition-System)

Real-time access control: **YOLOv5-face** detection, dlib alignment, face embeddings with cosine matching, access log, and a **Telegram photo alert** for unknown visitors.

`Python` `YOLOv5` `dlib` `OpenCV` `Telegram API`

</td>
</tr>
</table>

<br/>

<img src="assets/section-more-projects.svg" width="100%" alt="More projects"/>

| Area | Projects |
|---|---|
| 🧠 **AI / ML** | [English & Arabic Email Spam Detection](https://github.com/Zeyad-Tantawy1/English-Arabic-Email-Spam-Detection) — 193K emails, up to 98.8% · [Heart Disease Pipeline](https://github.com/Zeyad-Tantawy1/Heart-Disease-ML-Pipeline-Prediction-Clustering-Visualization) — tuned RF (AUC 0.85) + Streamlit app · [Digital Rock Classification](https://github.com/Zeyad-Tantawy1/Digital_Rock_segmentation) — 53 rock types · [Healthcare Test Classifier](https://github.com/Zeyad-Tantawy1/Healthcare-test-results-classification-using-Machine-Learning) — PSO-tuned SVM · [Hand Gesture CNN](https://github.com/Zeyad-Tantawy1/Hand-Gesture-Recognition) — 99.1% · [Credit Approval with a Genetic Algorithm](https://github.com/Zeyad-Tantawy1/Credit-Card-Approval-Genetic-Algorithm) · [Movie Recommender](https://github.com/Zeyad-Tantawy1/Movie-Recommendation-System) |
| 🔌 **Embedded** | [Smart Home Automation](https://github.com/Zeyad-Tantawy1/Smart-Home-Automation) — ATmega32, MCAL/HAL/APP layers · [AVR Stopwatch](https://github.com/Zeyad-Tantawy1/AVR-Stopwatch-with-7-Segment-Display) — interrupt-driven, 6-digit multiplexing |
| 🦾 **Robotics** | [Smart Turtle Controller](https://github.com/Zeyad-Tantawy1/ROS2-Smart-Turtle-Controller) — ROS 2 messages, parameters, services |
| 🌐 **Web** | [EgyptExploreHub](https://github.com/Zeyad-Tantawy1/Tour-Guide-Web-App) — Node.js, MongoDB, JWT · [Clinical Note Analysis](https://github.com/Zeyad-Tantawy1/Clinical_Note_Analysis) — PHP MVC + Gemini |
| 📊 **Internship tasks** | Regression, classification, clustering, recommendation and CNN projects from **Elevvo**, **Prodigy InfoTech** and **Codveda** |

<br/>

<img src="assets/section-tech-stack.svg" width="100%" alt="Tech stack"/>

<div align="center">

**Languages**<br/>
<img src="https://skillicons.dev/icons?i=py,c,cpp,cs,java,dart,bash&perline=7" />

**AI / ML**<br/>
<img src="https://skillicons.dev/icons?i=tensorflow,sklearn,opencv,pytorch&perline=7" />

**Embedded & Linux**<br/>
<img src="https://skillicons.dev/icons?i=linux,ubuntu,raspberrypi,arduino,cmake,qt&perline=7" />
<br/>
![Yocto](https://img.shields.io/badge/Yocto_Project-4E9D2D?style=flat-square) ![QEMU](https://img.shields.io/badge/QEMU-FF6600?style=flat-square&logo=qemu&logoColor=white) ![AVR](https://img.shields.io/badge/AVR_ATmega32-EF2B2D?style=flat-square) ![Protocols](https://img.shields.io/badge/UART_·_SPI_·_I2C_·_ADC_·_PWM-555?style=flat-square)

**Robotics**<br/>
<img src="https://skillicons.dev/icons?i=ros&perline=7" />
<br/>
![ROS 2 Jazzy](https://img.shields.io/badge/ROS_2-Jazzy-22314E?style=flat-square&logo=ros&logoColor=white) ![Gazebo](https://img.shields.io/badge/Gazebo-Harmonic-F58113?style=flat-square) ![Nav2](https://img.shields.io/badge/Nav2_·_SLAM_Toolbox-0A66C2?style=flat-square)

**Also**<br/>
<img src="https://skillicons.dev/icons?i=git,github,unity,flutter,nodejs,mongodb,mysql&perline=7" />

</div>

<br/>

<img src="assets/section-journey.svg" width="100%" alt="Journey"/>

<img src="assets/journey.svg" width="100%" alt="2025: ML internships (Elevvo, Prodigy, Codveda), EGPC, Embedded Systems program. 2026: Cisco, Embedded Linux Diploma, B.Sc. graduate, ROS 2 & Robotics Diploma. Next: Edge AI."/>

<br/>

<img src="assets/section-contributions.svg" width="100%" alt="Contributions"/>

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Zeyad-Tantawy1/Zeyad-Tantawy1/output/github-snake-dark.svg"/>
  <img alt="Snake eating my contribution graph" src="https://raw.githubusercontent.com/Zeyad-Tantawy1/Zeyad-Tantawy1/output/github-snake.svg"/>
</picture>
</div>

<br/>

<div align="center">

**Let's build something intelligent that runs on real hardware.** 🤝<br/>
[LinkedIn](https://www.linkedin.com/in/zeyad-tantawy-6a5859314/) · [Email](mailto:zeyadtantawy1@gmail.com)

<img src="assets/footer.svg" width="100%" alt="Thanks for visiting"/>

</div>
