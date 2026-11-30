<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/getservbyname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

getservbyname

Get port number associated with an Internet service and protocol

# Description

    int getservbyname(string $service, string $protocol)

`getservbyname` returns the Internet port which corresponds to `service` for the specified `protocol` as per `/etc/services`.

# Parameters

`service`  
The Internet service name, as a string.

`protocol`  
`protocol` is either `"tcp"` or `"udp"` (in lowercase).

# Return Values

Returns the port number, or `false` if `service` or `protocol` is not found.

# Examples

<div class="example">

<div class="title">

`getservbyname` example

</div>

```
<?php
$services = array('http', 'ftp', 'ssh', 'telnet', 'imap',
'smtp', 'nicname', 'gopher', 'finger', 'pop3', 'www');

foreach ($services as $service) {
    $port = getservbyname($service, 'tcp');
    echo $service . ": " . $port . "<br />\n";
}
?>

    
```

</div>

# See Also

`getservbyport`, <https://www.iana.org/assignments/port-numbers> for a complete list of port numbers.
