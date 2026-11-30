<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/withport.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::withPort

Modify the port component

# Description

    static Uri\Rfc3986\Uri::withPort(int $port)

Creates a new URI and modifies its port component.

# Parameters

`port`  
New port component.

# Return Values

The modified `Uri\Rfc3986\Uri` instance.

# Errors/Exceptions

# Examples

<div id="uri-rfc3986-uri.withport.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::withPort basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com:8080");
$uri = $uri->withPort(443);

echo $uri->getPort();
?>

   
```

    443

       

</div>

# See Also

Uri\Rfc3986\Uri::getPort

Uri\WhatWg\Url::withPort
