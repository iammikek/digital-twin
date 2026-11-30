<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/net-get-interfaces.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

net_get_interfaces

Get network interfaces

# Description

    array net_get_interfaces()

Returns an enumeration of network interfaces (adapters) on the local machine.

# Parameters

# Return Values

Returns an associative `array` where the key is the name of the interface and the value an associative array of interface attributes, .

Each interface associative array contains:

| Name | Description |
|----|----|
| description | Optional string value for description of the interface. Windows only. |
| mac | Optional string value for MAC address of the interface. Windows only. |
| mtu | Integer value for Maximum transmission unit (MTU) of the interface. Windows only. |
| unicast | Array of associative arrays, see Unicast attributes below. |
| up | Boolean status (on/off) for interface. |

Interface attributes

| Name    | Description                                      |
|---------|--------------------------------------------------|
| flags   | Integer value.                                   |
| family  | Integer value.                                   |
| address | String value for address in either IPv4 or IPv6. |
| netmask | String value for netmask in either IPv4 or IPv6. |

Unicast attributes

# Errors/Exceptions

Emits an `E_WARNING` on failure to get interface information.
