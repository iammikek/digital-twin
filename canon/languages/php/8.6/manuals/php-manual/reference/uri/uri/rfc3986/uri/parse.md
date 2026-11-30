<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/parse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::parse

Parse a URI

# Description

    static Uri\Rfc3986\Uri::parse(string $uri, [Uri\Rfc3986\Uri $baseUrl = null])

Parses a URI.

# Parameters

`uri`  
URI to parse.

`baseUrl`  
When a `string` is passed, `uri` is applied on `baseUrl`, if `uri` is a relative reference. If either `null` is passed, or `uri` is a not a relative reference, then `baseUrl` doesn't have any effect.

# Return Values

Returns a `Uri\Rfc3986\Uri` instance on success, or `null` on failure.

# Examples

<div id="uri-rfc3986-uri.parse.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::parse basic example

</div>

```
<?php

$uri = \Uri\Rfc3986\Uri::parse("https://example.com");

if ($uri !== null) {
    echo "Valid URI: " . $uri->toString();
} else {
    echo "Invalid URI";
}

   
```

    Valid URI: https://example.com

       

</div>

# See Also

Uri\Rfc3986\Uri::\_\_construct

Uri\Rfc3986\Uri::resolve

Uri\WhatWg\Url::parse
