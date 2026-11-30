<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-rfc822-parse-headers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_rfc822_parse_headers

Parse mail headers from a string

# Description

    stdClass imap_rfc822_parse_headers(string $headers, [string $default_hostname = "UNKNOWN"])

Gets an object of various header elements, similar to `imap_header`.

# Parameters

`headers`  
The parsed headers data

`default_hostname`  
The default host name

# Return Values

Returns an object similar to the one returned by `imap_header`, except for the flags and other properties that come from the IMAP server.

# See Also

`imap_rfc822_parse_adrlist`
