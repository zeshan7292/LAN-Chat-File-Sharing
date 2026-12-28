# LAN Chat & File Sharing System

## Overview
The LAN Chat & File Sharing System is a network-based application that allows users connected to the same Local Area Network (LAN) to communicate with each other and share files in real time. The project demonstrates the practical implementation of computer networking concepts, socket programming, and client-server communication.

## Objectives
- Enable real-time text communication between users on the same LAN.
- Allow users to send and receive files over the network.
- Implement client-server architecture.
- Understand TCP socket programming and network communication.
- Provide a simple and user-friendly communication system.

## Features
- Real-time messaging between connected clients.
- File sharing between users over a LAN.
- Multiple client connections.
- Client-server communication.
- Reliable data transmission using TCP sockets.
- Network-based communication without requiring an internet connection.

## Technologies Used
- **Programming Language:** [Add your language]
- **Networking:** TCP/IP Socket Programming
- **Architecture:** Client-Server Model
- **Platform:** Windows
- **Development Environment:** Visual Studio / Visual Studio Code

## System Architecture
The application follows a client-server architecture:

1. The server starts and listens for incoming client connections.
2. Clients connect to the server using its IP address and port number.
3. Connected clients can exchange text messages.
4. Clients can share files through the server.
5. The server manages communication and data transfer between clients.

## Installation and Setup

### 1. Clone the Repository
```bash
git clone https://github.com/zeshan7292/LAN-Chat-File-Sharing.git
```

### 2. Open the Project
Navigate to the project directory:

```bash
cd LAN-Chat-File-Sharing
```

Open the project in your preferred development environment.

### 3. Run the Application
- Start the server application first.
- Connect client applications using the server's IP address and port.
- Ensure all devices are connected to the same LAN.
- Start chatting and sharing files.

## Requirements
- Windows operating system.
- Devices connected to the same Local Area Network.
- Appropriate firewall permissions for network communication.
- Compatible runtime or development environment.

## Project Structure
```text
LAN-Chat-File-Sharing/
│
├── Server/
├── Client/
├── README.md
└── [Other project files]
```

*Note: Update the folder structure according to the actual project files.*

## Learning Outcomes
Through this project, we explored:
- TCP/IP networking concepts.
- Socket programming.
- Client-server architecture.
- Network communication and data transmission.
- File transfer mechanisms.
- Handling multiple client connections.

## Contributors
**Zeshan Shahzad**
**Arslan Asif**
**Humais Ahmad**
**Muhammad Muzammil**

## License
This project was developed for academic and educational purposes as part of the Computer Networks course at the University of Engineering and Technology (UET), Lahore.
