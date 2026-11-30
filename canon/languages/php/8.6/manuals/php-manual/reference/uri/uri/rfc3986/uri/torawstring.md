<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/torawstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::toRawString

Recompose the raw URI

# Description

    string Uri\Rfc3986\Uri::toRawString()

Recomposes the raw (non-normalized) URI to a `string`.

An IPv6 host is an exception: it is recomposed from its parsed form, and is therefore returned fully expanded and in lowercase, whatever notation the input used.

# Parameters

# Return Values

Returns the recomposed raw URI as a `string`.

# Examples

<div id="uri-rfc3986-uri.torawstring.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::toRawString basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com/foo/bar?baz");

echo $uri->toRawString();
?>

   
```

    https://example.com/foo/bar?baz

       

</div>

# See Also

Uri\Rfc3986\Uri::toString

Uri\WhatWg\Url::toAsciiString

Uri\WhatWg\Url::toUnicodeString
