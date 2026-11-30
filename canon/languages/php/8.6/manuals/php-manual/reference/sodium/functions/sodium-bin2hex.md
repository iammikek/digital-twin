<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-bin2hex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_bin2hex

Encode to hexadecimal

# Description

    string sodium_bin2hex(string $string)

Converts a raw binary string into a hex-encoded string. Unlike the standard hex-encoding function, `sodium_bin2hex` is constant-time (a property that is important for any code that touches cryptographic inputs, such as plaintexts or keys).

# Parameters

`string`  
Raw binary string.

# Return Values

Hex encoded string.
