<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/gethostbyname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gethostbyname

Get the IPv4 address corresponding to a given Internet host name

# Description

    string gethostbyname(string $hostname)

Returns the IPv4 address of the Internet host specified by `hostname`.

# Parameters

`hostname`  
The host name.

# Return Values

Returns the IPv4 address or a string containing the unmodified `hostname` on failure.

# Examples

<div class="example">

<div class="title">

A simple `gethostbyname` example

</div>

```
<?php
$ip = gethostbyname('www.example.com');

echo $ip;
?>

    
```

</div>

# See Also

`gethostbyaddr`, `gethostbynamel`, `inet_pton`, `inet_ntop`
