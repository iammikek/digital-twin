<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/gethost.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getHost

Retrieve the normalized host component

# Description

    string Uri\Rfc3986\Uri::getHost()

Retrieves the normalized host component.

# Parameters

# Return Values

Returns the normalized host component as a `string` if the host component exists, `null` is returned otherwise.

# Examples

<div id="uri-rfc3986-uri.gethost.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getHost basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com");

echo $uri->getHost();
?>

   
```

    example.com

       

</div>

# See Also

Uri\Rfc3986\Uri::getRawHost

Uri\Rfc3986\Uri::withHost

Uri\WhatWg\Url::getAsciiHost

Uri\WhatWg\Url::getUnicodeHost
