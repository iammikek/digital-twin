<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-demangle-mppe-key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_demangle_mppe_key

Derives mppe-keys from mangled data

# Description

    string radius_demangle_mppe_key(resource $radius_handle, string $mangled)

When using MPPE with MS-CHAPv2, the send- and recv-keys are mangled (see [RFC 2548](https://datatracker.ietf.org/doc/html/rfc2548)), however this function is useless, because I don't think that there is or will be a PPTP-MPPE implementation in PHP.

# Parameters

`mangled`  
The mangled data to demangle

# Return Values

Returns the demangled string, or `false` on error.
