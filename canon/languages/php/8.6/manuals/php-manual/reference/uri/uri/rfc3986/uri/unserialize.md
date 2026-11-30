<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/unserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::\_\_unserialize

Deserialize the data parameter into a Uri object

# Description

    void Uri\Rfc3986\Uri::__unserialize(array $data)

Deserializes a data parameter into a `Uri\Rfc3986\Uri` object.

# Parameters

`data`  
The serialized data as an `array`.

# Return Values

# Errors/Exceptions

If the \_\_unserialize method is called on an already existing URI, Error is thrown.

# See Also

Uri\Rfc3986\Uri::\_\_serialize

Uri\WhatWg\Url::\_\_unserialize
