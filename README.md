# Network MCP Server

## Overview
This project is a Python-based Model Context Protocol (MCP) server that connects to a Cisco router over SSH using Netmiko. It exposes tools for reading router information and making a real configuration change.

## Topology
PC (MCP Server + AI Agent) -> Switch -> Router -> NAT -> Internet

## Requirements
- Python 3.10+
- Cisco router reachable by SSH
- MCP Python SDK
- Netmiko
- Claude Desktop or another MCP-compatible AI client

## Tools Implemented
1. get_device_info
2. get_interfaces
3. get_routes
4. get_running_config
5. ping_from_router
6. set_interface_description

## Security
- Credentials are stored in environment variables
- Inputs are validated
- The write tool verifies the applied change
- Invalid inputs are handled gracefully

## Environment Variables
- DEVICE_TYPE
- DEVICE_HOST
- DEVICE_USERNAME
- DEVICE_PASSWORD
- DEVICE_SECRET

## Installation
```bash
pip install -r requirements.txt