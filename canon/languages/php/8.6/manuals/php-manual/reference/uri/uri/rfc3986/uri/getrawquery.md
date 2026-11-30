<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getrawquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getRawQuery

Retrieve the raw query component

# Description

    string Uri\Rfc3986\Uri::getRawQuery()

Retrieves the raw (non-normalized) query component.

# Parameters

# Return Values

Returns the raw query component as a `string` if the query component exists, `null` is returned otherwise.

# Examples

<div id="uri-rfc3986-uri.getrawquery.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getRawQuery basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com?foo=bar");

echo $uri->getRawQuery();
?>

   
```

    foo=bar

       

</div>

# See Also

Uri\Rfc3986\Uri::getQuery

Uri\Rfc3986\Uri::withQuery

Uri\WhatWg\Url::getQuery
