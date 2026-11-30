<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/unserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::\_\_unserialize

Deserialize the array from the data parameter into a Url object

# Description

    void Uri\WhatWg\Url::__unserialize(array $data)

Deserializes the `array` from the `data` parameter into a `Uri\WhatWg\Url` object.

# Parameters

`data`  
The serialized data as an `array`.

# Return Values

# Errors/Exceptions

If the \_\_unserialize method is called on an already existing URL, Error is thrown.

# See Also

Uri\WhatWg\Url::\_\_serialize

Uri\Rfc3986\Uri::\_\_unserialize
