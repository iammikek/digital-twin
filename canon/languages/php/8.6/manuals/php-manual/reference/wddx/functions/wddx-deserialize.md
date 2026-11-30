<!-- Source: PHP Documentation, php/doc-en, reference/wddx/functions/wddx-deserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

wddx_deserialize

Unserializes a WDDX packet

# Description

    mixed wddx_deserialize(string $packet)

Unserializes a WDDX `packet`.

> [!WARNING]
> Do not pass untrusted user input to `wddx_deserialize`. Unserialization can result in code being loaded and executed due to object instantiation and autoloading, and a malicious user may be able to exploit this. Use a safe, standard data interchange format such as JSON (via `json_decode` and `json_encode`) if you need to pass serialized data to the user.

# Parameters

`packet`  
A WDDX packet, as a string or stream.

# Return Values

Returns the deserialized value which can be a string, a number or an array. Note that structures are deserialized into associative arrays.
