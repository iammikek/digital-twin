<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-demangle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_demangle

Demangles data

# Description

    string radius_demangle(resource $radius_handle, string $mangled)

Some data (Passwords, MS-CHAPv1 MPPE-Keys) is mangled for security reasons, and must be demangled before you can use them.

# Parameters

`mangled`  
The mangled data to demangle

# Return Values

Returns the demangled string, or `false` on error.
