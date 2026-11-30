<!-- Source: PHP Documentation, php/doc-en, reference/geoip/functions/geoip-netspeedcell-by-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

geoip_netspeedcell_by_name

Get the Internet connection speed

# Description

    string geoip_netspeedcell_by_name(string $hostname)

The `geoip_netspeedcell_by_name` function will return the Internet connection type and speed corresponding to a hostname or an IP address.

This function is only available if using GeoIP Library version 1.4.8 or newer.

This function is currently only available to users who have bought a commercial GeoIP NetSpeedCell Edition. A warning will be issued if the proper database cannot be located.

The return value is a string, common values are:

- Cable/DSL

- Dialup

- Cellular

- Corporate

# Parameters

`hostname`  
The hostname or IP address.

# Return Values

Returns the connection speed on success, or `false` if the address cannot be found in the database.

# Examples

<div class="example">

<div class="title">

A `geoip_netspeedcell_by_name` example

</div>

This will output the connection speed of the host example.com.

```
<?php
$netspeed = geoip_netspeedcell_by_name('www.example.com');

if ($netspeed) {
    echo 'The connection type is: '. $netspeed;
}
?>

   
```

    The connection type is: Corporate

       

</div>
