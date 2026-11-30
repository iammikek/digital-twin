<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/getprotobynumber.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

getprotobynumber

Get protocol name associated with protocol number

# Description

    string getprotobynumber(int $protocol)

`getprotobynumber` returns the protocol name associated with protocol `protocol` as per `/etc/protocols`.

# Parameters

`protocol`  
The protocol number.

# Return Values

Returns the protocol name as a string, .

# See Also

`getprotobyname`
