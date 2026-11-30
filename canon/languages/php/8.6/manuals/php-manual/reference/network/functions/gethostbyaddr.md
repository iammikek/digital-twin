<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/gethostbyaddr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gethostbyaddr

Get the Internet host name corresponding to a given IP address

# Description

    string gethostbyaddr(string $ip)

Returns the host name of the Internet host specified by `ip`.

# Parameters

`ip`  
The host IP address.

# Return Values

Returns the host name on success, the unmodified `ip` on failure, or `false` on malformed input.

# Examples

<div class="example">

<div class="title">

A simple `gethostbyaddr` example

</div>

```
<?php
$hostname = gethostbyaddr($_SERVER['REMOTE_ADDR']);

echo $hostname;
?>

    
```

</div>

# See Also

`gethostbyname`, `gethostbynamel`
