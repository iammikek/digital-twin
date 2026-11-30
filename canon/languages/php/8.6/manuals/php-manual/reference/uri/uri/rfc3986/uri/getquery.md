<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getQuery

Retrieve the normalized query component

# Description

    string Uri\Rfc3986\Uri::getQuery()

Retrieves the normalized query component.

# Parameters

# Return Values

Returns the normalized query component as a `string` if the query component exists, `null` is returned otherwise.

# Examples

<div id="uri-rfc3986-uri.getquery.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getQuery basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com?foo=bar");

echo $uri->getQuery();
?>

   
```

    foo=bar

       

</div>

# See Also

Uri\Rfc3986\Uri::getRawQuery

Uri\Rfc3986\Uri::withQuery

Uri\WhatWg\Url::getQuery
