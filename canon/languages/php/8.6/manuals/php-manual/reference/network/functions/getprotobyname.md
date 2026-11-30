<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/getprotobyname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

getprotobyname

Get protocol number associated with protocol name

# Description

    int getprotobyname(string $protocol)

`getprotobyname` returns the protocol number associated with the protocol `protocol` as per `/etc/protocols`.

# Parameters

`protocol`  
The protocol name.

# Return Values

Returns the protocol number, .

# Examples

<div class="example">

<div class="title">

`getprotobyname` example

</div>

```
<?php
$protocol = 'tcp';
$get_prot = getprotobyname($protocol);
if ($get_prot === FALSE) {
    echo 'Invalid Protocol';
} else {
    echo 'Protocol #' . $get_prot;
}
?>

    
```

</div>

# See Also

`getprotobynumber`
