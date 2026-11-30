<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-config.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_config

Causes the library to read the given configuration file

# Description

    bool radius_config(resource $radius_handle, string $file)

Before issuing any Radius requests, the library must be made aware of the servers it can contact. The easiest way to configure the library is to call `radius_config`. `radius_config` causes the library to read a configuration file whose format is described in [radius.conf](https://www.freebsd.org/cgi/man.cgi?query=radius.conf).

# Parameters

`radius_handle`  

`file`  
The pathname of the configuration file is passed as the file argument to `radius_config`. The library can also be configured programmatically by calls to `radius_add_server`.

# Return Values

# See Also

radius_add_server
