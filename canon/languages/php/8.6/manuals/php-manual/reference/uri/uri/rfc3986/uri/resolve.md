<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/resolve.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::resolve

Resolve a URI with the current object as the base URI

# Description

    static Uri\Rfc3986\Uri::resolve(string $uri)

Resolves a URI - which may potentially be a relative reference - with the current object as the base URI.

# Parameters

`uri`  
A URI to apply on the current object.

# Return Values

A new `Uri\Rfc3986\Uri` instance.

# Errors/Exceptions

# Examples

<div id="uri-rfc3986-uri.resolve.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::resolve basic example

</div>

```
<?php

$uri = new \Uri\Rfc3986\Uri("https://example.com");
$uri = $uri->resolve("/foo");

echo $uri->toRawString();

   
```

    https://example.com/foo

       

</div>

# See Also

Uri\Rfc3986\Uri::\_\_construct

Uri\Rfc3986\Uri::parse

Uri\WhatWg\Url::resolve
