<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/gethostbynamel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gethostbynamel

Get a list of IPv4 addresses corresponding to a given Internet host name

# Description

    array gethostbynamel(string $hostname)

Returns a list of IPv4 addresses to which the Internet host specified by `hostname` resolves.

# Parameters

`hostname`  
The host name.

# Return Values

Returns an array of IPv4 addresses or `false` if `hostname` could not be resolved.

# Examples

<div class="example">

<div class="title">

`gethostbynamel` example

</div>

```
<?php
$hosts = gethostbynamel('www.example.com');
print_r($hosts);
?>

    
```

    Array
    (
        [0] => 192.0.34.166
    )

        

</div>

# See Also

`gethostbyname`, `gethostbyaddr`, `checkdnsrr`, `getmxrr`, the `named(8)` manual page
