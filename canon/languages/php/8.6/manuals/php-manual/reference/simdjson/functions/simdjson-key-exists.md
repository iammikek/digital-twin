<!-- Source: PHP Documentation, php/doc-en, reference/simdjson/functions/simdjson-key-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

simdjson_key_exists

Check if the JSON contains the value referred to by a JSON pointer.

# Description

    bool simdjson_key_exists(string $json, string $key, [int $depth])

Count the number of elements of the object/array found at the requested JSON pointer.

# Parameters

`json`  
The `json` `string` being queried.

`key`  
The JSON pointer `string`.

`depth`  
Maximum nesting depth of the structure being validated. The value must be greater than `0`, and less than or equal to `2147483647`. Callers should use reasonably small values, because larger depths require more buffer space and will increase the recursion depth, unlike the current `json_decode` implementation.

`throw_if_uncountable`  
When true, a `SimdJsonException` will be thrown instead of returning 0 when the value the JSON pointer points to is neither an object nor an array.

# Return Values

Returns `true` if the JSON pointer is valid and refers to a value found within a valid JSON string. Returns `false` if the JSON is valid but does not contain the JSON pointer.
