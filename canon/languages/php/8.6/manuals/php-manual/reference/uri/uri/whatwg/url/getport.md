<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/getport.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::getPort

Retrieve the port component

# Description

    int Uri\WhatWg\Url::getPort()

Retrieves the port component.

# Parameters

# Return Values

Returns the port component as an `int` if the port component exists, `null` is returned otherwise.

# Examples

<div id="uri-whatwg-url.getport.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::getPort basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com:8080");
var_dump($url->getPort());

// 443 is the default port for https, so it is not stored.
$url = new \Uri\WhatWg\Url("https://example.com:443");
var_dump($url->getPort());
?>

   
```

    int(8080)
    NULL

       

</div>

# See Also

Uri\WhatWg\Url::withPort

Uri\Rfc3986\Uri::getPort
