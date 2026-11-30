<!-- Source: PHP Documentation, php/doc-en, reference/geoip/functions/geoip-asnum-by-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

geoip_asnum_by_name

Get the Autonomous System Numbers (ASN)

# Description

    string geoip_asnum_by_name(string $hostname)

The `geoip_asnum_by_name` function will return the Autonomous System Numbers (ASN) associated with an IP address.

# Parameters

`hostname`  
The hostname or IP address.

# Return Values

Returns the ASN on success, or `false` if the address cannot be found in the database.

# Examples

<div class="example">

<div class="title">

A `geoip_asnum_by_name` example

</div>

This will output the ASN of the host www.example.com.

```
<?php
$asn = geoip_asnum_by_name('www.example.com');

if ($asn) {
    echo 'The ASN is: ' . $asn;
}
?>

   
```

    The ASN is: AS15133 EdgeCast Networks, Inc

       

</div>
