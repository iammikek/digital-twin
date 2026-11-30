<!-- Source: PHP Documentation, php/doc-en, reference/xmlrpc/functions/xmlrpc-is-fault.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xmlrpc_is_fault

Determines if an array value represents an XMLRPC fault

# Description

    bool xmlrpc_is_fault(array $arg)

# Parameters

`arg`  
Array returned by `xmlrpc_decode`.

# Return Values

Returns `true` if the argument means fault, `false` otherwise. Fault description is available in `$arg["faultString"]`, fault code is in `$arg["faultCode"]`.

# Examples

See example by `xmlrpc_encode_request`.

# See Also

`xmlrpc_decode`
