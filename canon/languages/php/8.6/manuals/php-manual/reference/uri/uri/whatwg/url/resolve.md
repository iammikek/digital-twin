<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/resolve.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::resolve

Resolve a URL with the current object as the base URL

# Description

    static Uri\WhatWg\Url::resolve(string $uri, [array $softErrors = null])

Resolves a valid URL string - which may potentially be a relative-URL string - with the current object as the base URL.

# Parameters

`uri`  
A valid URL string (e.g. `/foo` or `https://example.com/foo`) to apply on the current object.

`softErrors`  
An `array` to pass a list of `Uri\WhatWg\UrlValidationError` instances by reference to provide extended information about the soft errors triggered during reference resolution.

# Return Values

A new `Uri\WhatWg\Url` instance.

# Errors/Exceptions

# Examples

<div id="uri-whatwg-url.resolve.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::resolve basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com");
$url = $url->resolve("/foo");

echo $url->toAsciiString();
?>

   
```

    https://example.com/foo

       

</div>

# See Also

Uri\WhatWg\Url::\_\_construct

Uri\WhatWg\Url::parse

Uri\Rfc3986\Uri::resolve
