<!-- Source: PHP Documentation, php/doc-en, reference/stomp/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [stomp.default_broker](#ini.stomp.default-broker) | tcp://localhost:61613 | `INI_ALL` |  |
| [stomp.default_connection_timeout_sec](#ini.stomp.default-connection-timeout-sec) | 2 | `INI_ALL` |  |
| [stomp.default_connection_timeout_usec](#ini.stomp.default-connection-timeout-usec) | 0 | `INI_ALL` |  |
| [stomp.default_read_timeout_sec](#ini.stomp.default-read-timeout-sec) | 2 | `INI_ALL` |  |
| [stomp.default_read_timeout_usec](#ini.stomp.default-read-timeout-usec) | 0 | `INI_ALL` |  |

Stomp Configure Options

`stomp.default_broker` `string`  
The default broker URI to use when connecting to the message broker if no other URI is specified.

`stomp.default_connection_timeout_sec` `int`  
The seconds part of the default connection timeout.

`stomp.default_connection_timeout_usec` `int`  
The microseconds part of the default connection timeout.

`stomp.default_read_timeout_sec` `int`  
The seconds part of the default reading timeout.

`stomp.default_read_timeout_usec` `int`  
The microseconds part of the default reading timeout.
