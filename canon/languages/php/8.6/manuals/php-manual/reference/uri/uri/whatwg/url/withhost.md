<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/withhost.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::withHost

Modify the host component

# Description

    static Uri\WhatWg\Url::withHost(string $host)

Creates a new URL and modifies its host component.

# Parameters

`host`  
New host component.

# Return Values

The modified `Uri\WhatWg\Url` instance.

# Errors/Exceptions

# Examples

<div id="uri-whatwg-url.withhost.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::withHost basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com");
$url = $url->withHost("example.net");

echo $url->getAsciiHost();
?>

   
```

    example.net

       

</div>

# See Also

Uri\WhatWg\Url::getAsciiHost

Uri\WhatWg\Url::getUnicodeHost

Uri\Rfc3986\Uri::withHost
