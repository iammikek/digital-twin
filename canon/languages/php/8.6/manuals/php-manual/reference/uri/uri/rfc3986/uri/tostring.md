<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::toString

Recompose the normalized URI

# Description

    string Uri\Rfc3986\Uri::toString()

Recomposes the normalized URI to a `string`.

# Parameters

# Return Values

Returns the recomposed normalized URI as a `string`.

# Examples

<div id="uri-rfc3986-uri.tostring.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::toString basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com/foo/bar?baz");

echo $uri->toString();
?>

   
```

    https://example.com/foo/bar?baz

       

</div>

# See Also

Uri\Rfc3986\Uri::toRawString

Uri\WhatWg\Url::toAsciiString

Uri\WhatWg\Url::toUnicodeString
