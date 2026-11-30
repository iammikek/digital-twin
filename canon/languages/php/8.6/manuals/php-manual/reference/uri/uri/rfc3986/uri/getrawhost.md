<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getrawhost.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getRawHost

Retrieve the raw host component

# Description

    string Uri\Rfc3986\Uri::getRawHost()

Retrieves the raw (non-normalized) host component.

# Parameters

# Return Values

Returns the raw host component as a `string` if the host component exists, `null` is returned otherwise.

# Examples

<div id="uri-rfc3986-uri.getrawhost.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getRawHost basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com");

echo $uri->getRawHost();
?>

   
```

    example.com

       

</div>

# See Also

Uri\Rfc3986\Uri::getHost

Uri\Rfc3986\Uri::withHost

Uri\WhatWg\Url::getAsciiHost

Uri\WhatWg\Url::getUnicodeHost
