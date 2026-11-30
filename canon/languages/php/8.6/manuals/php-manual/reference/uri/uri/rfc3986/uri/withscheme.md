<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/withscheme.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::withScheme

Modify the scheme component

# Description

    static Uri\Rfc3986\Uri::withScheme(string $scheme)

Creates a new URI and modifies its scheme component.

# Parameters

`scheme`  
New scheme component.

# Return Values

The modified `Uri\Rfc3986\Uri` instance.

# Errors/Exceptions

# Examples

<div id="uri-rfc3986-uri.withscheme.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::withScheme basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com");
$uri = $uri->withScheme("http");

echo $uri->getScheme();
?>

   
```

    http

       

</div>

# See Also

Uri\Rfc3986\Uri::getRawScheme

Uri\Rfc3986\Uri::getScheme

Uri\WhatWg\Url::withScheme
