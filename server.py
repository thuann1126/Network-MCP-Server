import os
import re
import ipaddress
from dotenv import load_dotenv
from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException
from mcp.server.fastmcp import FastMCP

load_dotenv()

mcp = FastMCP("network-tools")


def validate_ipv4(value: str) -> str:
    try:
        ipaddress.IPv4Address(value)
        return value
    except ValueError:
        raise ValueError(f"Invalid IPv4 address: {value}")


def validate_interface_name(interface: str) -> str:
    # Accept common Cisco interface names
    pattern = r"^(GigabitEthernet|FastEthernet|Ethernet|Loopback|Serial|Vlan)\d+([/\.\-]\d+)*$"
    if not re.match(pattern, interface):
        raise ValueError(f"Invalid interface name: {interface}")
    return interface


def validate_description(text: str) -> str:
    if len(text) > 100:
        raise ValueError("Description too long. Max 100 characters.")
    if "\n" in text or "\r" in text:
        raise ValueError("Description must be a single line.")
    return text


def get_device_params():
    required = [
        "DEVICE_TYPE",
        "DEVICE_HOST",
        "DEVICE_USERNAME",
        "DEVICE_PASSWORD",
    ]

    missing = [k for k in required if not os.getenv(k)]
    if missing:
        raise ValueError(f"Missing environment variables: {', '.join(missing)}")

    return {
        "device_type": os.getenv("DEVICE_TYPE"),
        "host": os.getenv("DEVICE_HOST"),
        "username": os.getenv("DEVICE_USERNAME"),
        "password": os.getenv("DEVICE_PASSWORD"),
        "secret": os.getenv("DEVICE_SECRET", ""),
    }


def run_show_command(command: str) -> str:
    device = get_device_params()
    try:
        with ConnectHandler(**device) as conn:
            if device.get("secret"):
                conn.enable()
            output = conn.send_command(command)
            return output
    except NetmikoAuthenticationException:
        return "Authentication failed. Check DEVICE_USERNAME / DEVICE_PASSWORD."
    except NetmikoTimeoutException:
        return "Connection timed out. Check reachability and SSH access."
    except Exception as e:
        return f"Error: {str(e)}"


def run_config_commands(commands: list[str]) -> str:
    device = get_device_params()
    try:
        with ConnectHandler(**device) as conn:
            if device.get("secret"):
                conn.enable()
            output = conn.send_config_set(commands)
            return output
    except NetmikoAuthenticationException:
        return "Authentication failed. Check DEVICE_USERNAME / DEVICE_PASSWORD."
    except NetmikoTimeoutException:
        return "Connection timed out. Check reachability and SSH access."
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool()
async def get_device_info() -> str:
    """Get hostname, IOS version, uptime, and hardware summary from the router."""
    return run_show_command("show version")


@mcp.tool()
async def get_interfaces() -> str:
    """Get a brief summary of router interfaces and IP addresses."""
    return run_show_command("show ip interface brief")


@mcp.tool()
async def get_routes() -> str:
    """Get the router IP routing table."""
    return run_show_command("show ip route")


@mcp.tool()
async def get_running_config() -> str:
    """Get the running configuration from the router."""
    return run_show_command("show running-config")


@mcp.tool()
async def ping_from_router(destination_ip: str) -> str:
    """Ping an IPv4 address from the router.

    Args:
        destination_ip: The IPv4 address to ping from the router.
    """
    try:
        validate_ipv4(destination_ip)
    except ValueError as e:
        return f"Validation error: {str(e)}"

    return run_show_command(f"ping {destination_ip}")


@mcp.tool()
async def set_interface_description(interface: str, description: str) -> str:
    """Set an interface description on the router and verify it.

    Args:
        interface: Cisco interface name, e.g. GigabitEthernet0/0
        description: New interface description
    """
    try:
        validate_interface_name(interface)
        validate_description(description)
    except ValueError as e:
        return f"Validation error: {str(e)}"

    config_commands = [
        f"interface {interface}",
        f"description {description}",
        "end"
    ]

    config_output = run_config_commands(config_commands)
    verify_output = run_show_command(f"show running-config interface {interface}")

    return (
        "Configuration result:\n"
        f"{config_output}\n\n"
        "Verification:\n"
        f"{verify_output}"
    )


if __name__ == "__main__":
    mcp.run()