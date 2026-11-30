<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/checkdnsrr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

checkdnsrr

Check DNS records corresponding to a given Internet host name or IP address

# Description

    bool checkdnsrr(string $hostname, [string $type = "MX"])

Searches DNS for records of type `type` corresponding to `hostname`.

# Parameters

`hostname`  
`hostname` may either be the IP address in dotted-quad notation or the host name.

`type`  
`type` may be any one of: A, MX, NS, SOA, PTR, CNAME, AAAA, A6, SRV, NAPTR, TXT or ANY.

# Return Values

Returns `true` if any records are found; returns `false` if no records were found or if an error occurred.

# Notes

> [!NOTE]
> For compatibility with Windows before this was implemented, then try the [PEAR](https://pear.php.net/) class [Net_DNS](https://pear.php.net/package/Net_DNS).

# See Also

`dns_get_record`, `getmxrr`, `gethostbyaddr`, `gethostbyname`, `gethostbynamel`, the named(8) manual page
