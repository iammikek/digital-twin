<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfixedarray/jsonserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFixedArray::jsonSerialize

Returns a representation that can be converted to JSON

# Description

    array SplFixedArray::jsonSerialize()

Serializes the array to a value that can be serialized natively by `json_encode`.

# Parameters

# Return Values

Returns array data which can be serialized by `json_encode`, which is a value of any type other than a `resource`.
