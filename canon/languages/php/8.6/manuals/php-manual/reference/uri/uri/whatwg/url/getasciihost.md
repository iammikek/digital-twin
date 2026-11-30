<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/getasciihost.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::getAsciiHost

Retrieve the host component as an ASCII

string

# Description

    string Uri\WhatWg\Url::getAsciiHost()

Retrieves the host component as a `string` using punycode transcription instead of Unicode characters.

# Parameters

# Return Values

Returns the host component as an ASCII `string` if the host component exists, `null` is returned otherwise.

# Examples

<div id="uri-whatwg-url.getasciihost.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::getAsciiHost basic example

</div>

```
<?php

$url = new \Uri\WhatWg\Url("https://täst.example.com");

echo $url->getAsciiHost();

   
```

    xn--tst-qla.example.com

       

</div>

# See Also

Uri\WhatWg\Url::getUnicodeHost

Uri\WhatWg\Url::withHost

Uri\Rfc3986\Uri::getRawHost

Uri\Rfc3986\Uri::getHost
