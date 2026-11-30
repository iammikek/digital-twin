<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/withhost.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::withHost

Modify the host component

# Description

    static Uri\Rfc3986\Uri::withHost(string $host)

Creates a new URI and modifies its host component.

# Parameters

`host`  
New host component.

# Return Values

The modified `Uri\Rfc3986\Uri` instance.

# Errors/Exceptions

# Examples

<div id="uri-rfc3986-uri.withhost.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::withHost basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com");
$uri = $uri->withHost("example.net");

echo $uri->getHost();
?>

   
```

    example.net

       

</div>

# See Also

Uri\Rfc3986\Uri::getHost

Uri\Rfc3986\Uri::getRawHost

Uri\WhatWg\Url::withHost
