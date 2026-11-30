<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/withquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::withQuery

Modify the query component

# Description

    static Uri\Rfc3986\Uri::withQuery(string $query)

Creates a new URI and modifies its query component.

# Parameters

`query`  
New query component.

# Return Values

The modified `Uri\Rfc3986\Uri` instance.

# Errors/Exceptions

# Examples

<div id="uri-rfc3986-uri.withquery.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::withQuery basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com?foo=bar");
$uri = $uri->withQuery("foo=baz");

echo $uri->getQuery();
?>

   
```

    foo=baz

       

</div>

# See Also

Uri\Rfc3986\Uri::getRawQuery

Uri\Rfc3986\Uri::getQuery

Uri\WhatWg\Url::withQuery
