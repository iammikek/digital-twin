<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/parse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::parse

Parse a URL

# Description

    static Uri\WhatWg\Url::parse(string $uri, [Uri\WhatWg\Url $baseUrl = null], [array $errors = null])

Parses a URL.

# Parameters

`uri`  
A URL string to parse, for instance `https://example.com/foo`. A relative-URL string such as `/foo` is only accepted when `baseUrl` is given.

`baseUrl`  
When a `string` is passed, `uri` is applied on `baseUrl`, if `uri` is a relative-URL string. If either `null` is passed, or `uri` is a not a relative-URL string, then `baseUrl` doesn't have any effect.

`errors`  
An `array` to pass a list of `Uri\WhatWg\UrlValidationError` instances by reference to provide extended information about the errors triggered during parsing.

# Return Values

Returns a `Uri\WhatWg\Url` instance on success, or `null` on failure.

# Examples

<div id="uri-whatwg-url.parse.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::parse basic example

</div>

```
<?php

$url = \Uri\WhatWg\Url::parse("https://example.com");

if ($url !== null) {
    echo "Valid URL: " . $url->toAsciiString();
} else {
    echo "Invalid URL";
}

   
```

    Valid URL: https://example.com/

       

</div>

# See Also

Uri\WhatWg\Url::\_\_construct

Uri\WhatWg\Url::resolve

Uri\Rfc3986\Uri::parse
