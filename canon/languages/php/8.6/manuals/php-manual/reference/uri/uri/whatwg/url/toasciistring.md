<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/toasciistring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::toAsciiString

Recompose the URL as an ASCII

string

# Description

    string Uri\WhatWg\Url::toAsciiString()

Recomposes the URL as an ASCII `string`, using punycode transcription instead of Unicode characters in the host component.

# Parameters

# Return Values

Returns the recomposed URL as an ASCII `string`.

# Examples

<div id="uri-whatwg-url.toasciistring.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::toAsciiString basic example

</div>

```
<?php

$url = new \Uri\WhatWg\Url("https://täst.example.com/foo/bar?baz");

echo $url->toAsciiString();

   
```

    https://xn--tst-qla.example.com/foo/bar?baz

       

</div>

# See Also

Uri\WhatWg\Url::toUnicodeString

Uri\Rfc3986\Uri::toRawString

Uri\Rfc3986\Uri::toString
