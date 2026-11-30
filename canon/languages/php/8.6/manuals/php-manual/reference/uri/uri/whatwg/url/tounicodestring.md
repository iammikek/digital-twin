<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/tounicodestring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::toUnicodeString

Recompose the URL as a Unicode

string

# Description

    string Uri\WhatWg\Url::toUnicodeString()

Recomposes the URL as a `string`, where the host component may contain Unicode characters.

# Parameters

# Return Values

Returns the recomposed URL as a Unicode `string`.

# Examples

<div id="uri-whatwg-url.tounicodestring.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::toUnicodeString basic example

</div>

```
<?php

$url = new \Uri\WhatWg\Url("https://xn--tst-qla.example.com/foo/bar?baz");

echo $url->toUnicodeString();

   
```

    https://täst.example.com/foo/bar?baz

       

</div>

# See Also

Uri\WhatWg\Url::toAsciiString

Uri\Rfc3986\Uri::toRawString

Uri\Rfc3986\Uri::toString
