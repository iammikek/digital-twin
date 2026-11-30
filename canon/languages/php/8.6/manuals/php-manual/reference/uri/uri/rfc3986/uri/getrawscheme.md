<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getrawscheme.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getRawScheme

Retrieve the raw scheme component

# Description

    string Uri\Rfc3986\Uri::getRawScheme()

Retrieves the raw (non-normalized) scheme component.

# Parameters

# Return Values

Returns the raw scheme component as a `string` if the scheme component exists, `null` is returned otherwise.

# Examples

<div id="uri-rfc3986-uri.getrawscheme.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getRawScheme basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com");

echo $uri->getRawScheme();
?>

   
```

    https

       

</div>

# See Also

Uri\Rfc3986\Uri::getScheme

Uri\Rfc3986\Uri::withScheme

Uri\WhatWg\Url::getScheme
