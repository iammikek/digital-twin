<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/withquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::withQuery

Modify the query component

# Description

    static Uri\WhatWg\Url::withQuery(string $query)

Creates a new URL and modifies its query component.

# Parameters

`query`  
New query component.

# Return Values

The modified `Uri\WhatWg\Url` instance.

# Errors/Exceptions

# Examples

<div id="uri-whatwg-url.withquery.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::withQuery basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com?foo=bar");
$url = $url->withQuery("foo=baz");

echo $url->getQuery();
?>

   
```

    foo=baz

       

</div>

# See Also

Uri\WhatWg\Url::getQuery

Uri\Rfc3986\Uri::withQuery
