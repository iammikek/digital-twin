<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getrawpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getRawPath

Retrieve the raw path component

# Description

    string Uri\Rfc3986\Uri::getRawPath()

Retrieves the raw (non-normalized) path component.

# Parameters

# Return Values

Returns the raw path component as a `string`.

# Examples

<div id="uri-rfc3986-uri.getrawpath.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getRawPath basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com/foo/bar");

echo $uri->getRawPath();
?>

   
```

    /foo/bar

       

</div>

# See Also

Uri\Rfc3986\Uri::getPath

Uri\Rfc3986\Uri::withPath

Uri\WhatWg\Url::getPath
