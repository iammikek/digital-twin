<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/withpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::withPath

Modify the path component

# Description

    static Uri\Rfc3986\Uri::withPath(string $path)

Creates a new URI and modifies its path component.

# Parameters

`path`  
New path component.

# Return Values

The modified `Uri\Rfc3986\Uri` instance.

# Errors/Exceptions

# Examples

<div id="uri-rfc3986-uri.withpath.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::withPath basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com/foo/bar");
$uri = $uri->withPath("/baz");

echo $uri->getPath();
?>

   
```

    /baz

       

</div>

# See Also

Uri\Rfc3986\Uri::getPath

Uri\Rfc3986\Uri::getRawPath

Uri\WhatWg\Url::withPath
