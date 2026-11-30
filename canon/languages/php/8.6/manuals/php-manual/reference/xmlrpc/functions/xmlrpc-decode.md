<!-- Source: PHP Documentation, php/doc-en, reference/xmlrpc/functions/xmlrpc-decode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xmlrpc_decode

Decodes XML into native PHP types

# Description

    mixed xmlrpc_decode(string $xml, [string $encoding = "iso-8859-1"])

# Parameters

`xml`  
XML response returned by XMLRPC method.

`encoding`  
Input encoding supported by iconv.

# Return Values

Returns either an array, or an integer, or a string, or a boolean according to the response returned by the XMLRPC method.

# Examples

See example by `xmlrpc_encode_request`.

# See Also

`xmlrpc_encode_request`, `xmlrpc_is_fault`
