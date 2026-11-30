<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/withpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::withPath

Modify the path component

# Description

    static Uri\WhatWg\Url::withPath(string $path)

Creates a new URL and modifies its path component.

# Parameters

`path`  
New path component.

# Return Values

The modified `Uri\WhatWg\Url` instance.

# Errors/Exceptions

# Examples

<div id="uri-whatwg-url.withpath.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::withPath basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com/foo/bar");
$url = $url->withPath("/baz");

echo $url->getPath();
?>

   
```

    /baz

       

</div>

# See Also

Uri\WhatWg\Url::getPath

Uri\Rfc3986\Uri::withPath
