<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/getquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::getQuery

Retrieve the query component

# Description

    string Uri\WhatWg\Url::getQuery()

Retrieves the query component.

# Parameters

# Return Values

Returns the query component as a `string` if the query component exists, `null` is returned otherwise.

# Examples

<div id="uri-whatwg-url.getquery.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::getQuery basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com?foo/bar");

echo $url->getQuery();
?>

   
```

    foo/bar

       

</div>

# See Also

Uri\WhatWg\Url::withQuery

Uri\Rfc3986\Uri::getRawQuery

Uri\Rfc3986\Uri::getQuery
