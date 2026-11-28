DOMAIN = "wavin_ahc9000"
NAME = "Wavin Floor Heating"
CONF_HOST = "host"
CONF_PORT = "port"
CONF_NOISE_PSK = "noise_psk"
CONF_EXTERNAL_SENSORS = "external_sensors"
CONF_MIN_TEMP = "min_temp"
CONF_MAX_TEMP = "max_temp"
DEFAULT_PORT = 6053
DEFAULT_MIN_TEMP = 5.0
DEFAULT_MAX_TEMP = 35.0
TOPOLOGY_NAME = "Wavin Zone Topology"
TOPOLOGY_NAMES = ("Wavin Zone Topology", "Wavin Sentio Topology")
TOPOLOGY_NAME_PREFIXES = TOPOLOGY_NAMES


def is_topology_name(name: str | None) -> bool:
    """Return true for the base topology sensor and per-controller variants."""
    if not name:
        return False
    return any(name == base or name.startswith(f"{base} ") for base in TOPOLOGY_NAME_PREFIXES)
