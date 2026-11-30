<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/getunicodehost.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::getUnicodeHost

Retrieve the host component as an Unicode

string

# Description

    string Uri\WhatWg\Url::getUnicodeHost()

Retrieves the host component as a `string`, which may contain Unicode characters.

# Parameters

# Return Values

Returns the host component as a Unicode `string` if the host component exists, `null` is returned otherwise.

# Examples

<div id="uri-whatwg-url.getunicodehost.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::getUnicodeHost basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com");

echo $url->getUnicodeHost();
?>

   
```

    example.com

       

</div>

# See Also

Uri\WhatWg\Url::getAsciiHost

Uri\WhatWg\Url::withHost

Uri\Rfc3986\Uri::getRawHost

Uri\Rfc3986\Uri::getHost
