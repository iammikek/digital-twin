<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/withport.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::withPort

Modify the port component

# Description

    static Uri\WhatWg\Url::withPort(int $port)

Creates a new URL and modifies its port component.

# Parameters

`port`  
New port component.

# Return Values

The modified `Uri\WhatWg\Url` instance.

# Errors/Exceptions

# Examples

<div id="uri-whatwg-url.withport.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::withPort basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com:8080");

// 443 is the default port for https, so it is not stored.
$url = $url->withPort(443);
var_dump($url->getPort());

$url = $url->withPort(8443);
var_dump($url->getPort());
?>

   
```

    NULL
    int(8443)

       

</div>

# See Also

Uri\WhatWg\Url::getPort

Uri\Rfc3986\Uri::withPort
