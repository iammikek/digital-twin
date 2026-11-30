<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/long2ip.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

long2ip

Converts a long integer address into a string in (IPv4) Internet standard dotted format

# Description

    string long2ip(int $ip)

The function `long2ip` generates an Internet address in dotted format (i.e.: aaa.bbb.ccc.ddd) from the long integer representation.

# Parameters

`ip`  
A proper address representation in long integer.

# Return Values

Returns the Internet IP address as a `string`.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Return type changed from `stringfalse` to `string`. |
| 7.1.0 | The parameter type of `ip` has been changed from `string` to `int`. |

# Notes

> [!NOTE]
> On 32-bit architectures, casting integer representations of IP addresses from `string` to `int` will not give correct results for numbers which exceed `PHP_INT_MAX`.

# See Also

`ip2long`
