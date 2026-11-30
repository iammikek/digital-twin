<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/withscheme.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::withScheme

Modify the scheme component

# Description

    static Uri\WhatWg\Url::withScheme(string $scheme)

Creates a new URL and modifies its scheme component.

# Parameters

`scheme`  
New scheme component.

# Return Values

The modified `Uri\WhatWg\Url` instance.

# Errors/Exceptions

# Examples

<div id="uri-whatwg-url.withscheme.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::withScheme basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com");
$url = $url->withScheme("http");

echo $url->getScheme();
?>

   
```

    http

       

</div>

# See Also

Uri\WhatWg\Url::getScheme

Uri\Rfc3986\Uri::withScheme
