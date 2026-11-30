<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/inet-ntop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

inet_ntop

Converts a packed internet address to a human readable representation

# Description

    string inet_ntop(string $ip)

This function converts a 32bit IPv4, or 128bit IPv6 address (if PHP was built with IPv6 support enabled) into an address family appropriate string representation.

# Parameters

`ip`  
A 32bit IPv4, or 128bit IPv6 address.

# Return Values

Returns a string representation of the address.

# Examples

<div class="example">

<div class="title">

`inet_ntop` Example

</div>

```
<?php
$packed = chr(127) . chr(0) . chr(0) . chr(1);
$expanded = inet_ntop($packed);

/* Outputs: 127.0.0.1 */
echo $expanded;

$packed = str_repeat(chr(0), 15) . chr(1);
$expanded = inet_ntop($packed);

/* Outputs: ::1 */
echo $expanded;
?>

    
```

</div>

# See Also

`long2ip`, `ip2long`, `inet_pton`
