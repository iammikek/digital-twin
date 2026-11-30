<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/ip2long.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ip2long

Converts a string containing an (IPv4) Internet Protocol dotted address into a long integer

# Description

    int ip2long(string $ip)

The function `ip2long` generates a long integer representation of IPv4 Internet network address from its Internet standard format (dotted string) representation.

`ip2long` will also work with non-complete IP addresses. Read <https://ps-2.kev009.com/wisclibrary/aix52/usr/share/man/info/en_US/a_doc_lib/libs/commtrf2/inet_addr.htm> for more info.

# Parameters

`ip`  
A standard format address.

# Return Values

Returns the long integer or `false` if `ip` is invalid.

# Examples

<div class="example">

<div class="title">

`ip2long` Example

</div>

```
<?php
$ip = gethostbyname('www.example.com');
$out = "The following URLs are equivalent:<br />\n";
$out .= 'http://www.example.com/, http://' . $ip . '/, and http://' . sprintf("%u", ip2long($ip)) . "/<br />\n";
echo $out;
?>

    
```

</div>

<div class="example">

<div class="title">

Displaying an IP address

</div>

This second example shows how to print a converted address with the `printf` function:

```
<?php
$ip   = gethostbyname('www.example.com');
$long = ip2long($ip);

if ($long == -1 || $long === FALSE) {
    echo 'Invalid IP, please try again';
} else {
    echo $ip   . "\n";            // 192.0.34.166
    echo $long . "\n";            // 3221234342 (-1073732954 on 32-bit systems, due to integer overflow)
    printf("%u\n", ip2long($ip)); // 3221234342
}
?>

    
```

</div>

# Notes

> [!NOTE]
> Because PHP's `int` type is signed, and many IP addresses will result in negative integers on 32-bit architectures, you need to use the "%u" formatter of `sprintf` or `printf` to get the string representation of the unsigned IP address.

> [!NOTE]
> `ip2long` will return `-1` for the IP `255.255.255.255` on 32-bit systems due to the integer value overflowing.

# See Also

`long2ip`, `sprintf`
