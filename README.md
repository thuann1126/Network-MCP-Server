# MCP Server with Claude Desktop
## Overview

This project implements a Model Context Protocol (MCP) server integrated with Claude Desktop to enable AI-driven tool execution. The system allows Claude to interact with backend functions such as network automation using Python.

## Lab Environment Setup
Prerequisites

Make sure you have the following installed:

Python 3.10+
Visual Studio Code
Claude Desktop
Git (optional)
Step 1: Clone or Download the Project
git clone <your-repo-url>
cd <your-project-folder>
Step 2: Create a Virtual Environment
python -m venv .venv

Activate it:

Windows (PowerShell):

.\.venv\Scripts\Activate.ps1

Windows (CMD):

.\.venv\Scripts\activate
Step 3: Install Dependencies
pip install --upgrade pip
pip install -r requirements.txt

If no requirements file:

pip install mcp netmiko python-dotenv

## Install and Run MCP Server
Project Structure Example
project/
│── server.py
│── .env
│── .gitignore
│── claude_desktop_config.json
│── requirements.txt
Run the MCP Server
python server.py

If configured correctly, the server will start and wait for requests from Claude Desktop.

## Environment Variables Setup

Create a .env file:

OPENAI_API_KEY=your_api_key_here

Load it in Python:

from dotenv import load_dotenv
import os

load_dotenv()
4. List of Tools

Below are the tools implemented in the MCP server:

1. Network Connection Tool
Uses netmiko to connect to network devices
Can execute commands such as show ip interface brief
2. Custom MCP Tools
Defined using FastMCP
Allow Claude to trigger backend logic
Example:
Run a command on a router
Return structured output

## Connect AI Agent (Claude Desktop)
Step 1: Configure Claude Desktop

Create or edit:

claude_desktop_config.json

Example:

{
  "mcpServers": {
    "local-server": {
      "command": "python",
      "args": ["server.py"],
      "cwd": "C:\\path\\to\\your\\project"
    }
  }
}
Step 2: Restart Claude Desktop

After saving the config file:

Restart Claude Desktop
Your MCP server should now be available
Step 3: Verify Connection

Ask Claude something like:

List available tools

If working correctly, Claude will detect your MCP tools.

## Example Interactions
Example 1: Network Command

User:

Run show ip interface brief on the router

Claude:

Calls MCP tool
Executes Netmiko command
Returns output
Example 2: Tool Execution

User:

Check device status

Claude:

Selects appropriate MCP tool
Sends request to server
Displays result
Example 3: General Query with Tool Use

User:

Get routing table information

Claude:

Determines tool is required
Executes backend function
Returns structured data

## Security Considerations
.env file is excluded using .gitignore
No API keys are hardcoded
Local communication with Claude Desktop reduces external exposure
Credentials for network devices should be stored securely

## Troubleshooting
Import Errors
Ensure correct Python interpreter in VS Code
Activate virtual environment
Reinstall dependencies
Claude Cannot Detect MCP Server
Check claude_desktop_config.json path
Restart Claude Desktop
Ensure server is running
Module Not Found (mcp.server.fastmcp)
Reinstall MCP package:
pip install --upgrade mcp

## Conclusion

This project demonstrates how to integrate an MCP server with Claude Desktop to enable AI-powered automation. The modular design allows easy expansion and secure execution of backend tasks.
