<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/inet-pton.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

inet_pton

Converts a human readable IP address to its packed in_addr representation

# Description

    string inet_pton(string $ip)

This function converts a human readable IPv4 or IPv6 address (if PHP was built with IPv6 support enabled) into an address family appropriate 32bit or 128bit binary structure.

# Parameters

`ip`  
A human readable IPv4 or IPv6 address.

# Return Values

Returns the `in_addr` representation of the given `ip`, or `false` if a syntactically invalid `ip` is given (for example, an IPv4 address without dots or an IPv6 address without colons).

# Examples

<div class="example">

<div class="title">

`inet_pton` Example

</div>

```
 
<?php
$in_addr = inet_pton('127.0.0.1');
 
$in6_addr = inet_pton('::1');
?>

    
```

</div>

# See Also

`ip2long`, `long2ip`, `inet_ntop`
