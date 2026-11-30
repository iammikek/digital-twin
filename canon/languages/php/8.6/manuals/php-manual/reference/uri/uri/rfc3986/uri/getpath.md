<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getPath

Retrieve the normalized path component

# Description

    string Uri\Rfc3986\Uri::getPath()

Retrieves the normalized path component.

# Parameters

# Return Values

Returns the normalized path component as a `string`.

# Examples

<div id="uri-rfc3986-uri.getpath.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getPath basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com/foo/bar");

echo $uri->getPath();
?>

   
```

    /foo/bar

       

</div>

# See Also

Uri\Rfc3986\Uri::getRawPath

Uri\Rfc3986\Uri::withPath

Uri\WhatWg\Url::getPath
