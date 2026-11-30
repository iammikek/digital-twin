<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/getpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::getPath

Retrieve the path component

# Description

    string Uri\WhatWg\Url::getPath()

Retrieves the path component.

# Parameters

# Return Values

Returns the path component as a `string`.

# Examples

<div id="uri-whatwg-url.getpath.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::getPath basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com/foo/bar");

echo $url->getPath();
?>

   
```

    /foo/bar

       

</div>

# See Also

Uri\WhatWg\Url::withPath

Uri\Rfc3986\Uri::getRawPath

Uri\Rfc3986\Uri::getPath
