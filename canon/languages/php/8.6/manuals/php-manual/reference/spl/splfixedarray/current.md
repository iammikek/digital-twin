<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfixedarray/current.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFixedArray::current

Return current array entry

# Description

    mixed SplFixedArray::current()

Get the current array element.

# Parameters

# Return Values

The current element value.

# Errors/Exceptions

Throws `RuntimeException` when the internal array pointer points to an invalid index or is out of bounds.

# Changelog

| Version | Description                             |
|---------|-----------------------------------------|
| 8.0.0   | Use SplFixedArray::getIterator instead. |
