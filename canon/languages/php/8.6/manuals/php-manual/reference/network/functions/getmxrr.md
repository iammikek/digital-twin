<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/getmxrr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

getmxrr

Get MX records corresponding to a given Internet host name

# Description

    bool getmxrr(string $hostname, array $hosts, [array $weights = null])

Searches DNS for MX records corresponding to `hostname`.

# Parameters

`hostname`  
The Internet host name.

`hosts`  
A list of the MX records found is placed into the array `hosts`.

`weights`  
If the `weights` array is given, it will be filled with the weight information gathered.

# Return Values

Returns `true` if any records are found; returns `false` if no records were found or if an error occurred.

# Notes

> [!NOTE]
> This function should not be used for the purposes of address verification. Only the mailexchangers found in DNS are returned, however, according to [RFC 2821](https://datatracker.ietf.org/doc/html/rfc2821) when no mail exchangers are listed, `hostname` itself should be used as the only mail exchanger with a priority of `0`.

> [!NOTE]
> For compatibility with Windows before this was implemented, then try the [PEAR](https://pear.php.net/) class [Net_DNS](https://pear.php.net/package/Net_DNS).

# See Also

`checkdnsrr`, `dns_get_record`, `gethostbyname`, `gethostbynamel`, `gethostbyaddr`, the `named(8)` manual page
