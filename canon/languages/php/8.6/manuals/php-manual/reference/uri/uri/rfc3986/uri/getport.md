<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getport.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getPort

Retrieve the normalized port component

# Description

    int Uri\Rfc3986\Uri::getPort()

Retrieves the normalized port component.

# Parameters

# Return Values

Returns the normalized port component as an `int` if the port component exists, `null` is returned otherwise.

# Examples

<div id="uri-rfc3986-uri.getport.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getPort basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com:443");

echo $uri->getPort();
?>

   
```

    443

       

</div>

# See Also

Uri\Rfc3986\Uri::withPort

Uri\WhatWg\Url::getPort
