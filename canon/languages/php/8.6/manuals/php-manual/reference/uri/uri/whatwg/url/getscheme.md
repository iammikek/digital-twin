<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/getscheme.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::getScheme

Retrieve the scheme component

# Description

    string Uri\WhatWg\Url::getScheme()

Retrieves the scheme component.

# Parameters

# Return Values

Returns the scheme component as a `string` if the scheme component exists, `null` is returned otherwise.

# Examples

<div id="uri-whatwg-url.getscheme.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::getScheme basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com");

echo $url->getScheme();
?>

   
```

    https

       

</div>

# See Also

Uri\WhatWg\Url::withScheme

Uri\Rfc3986\Uri::getRawScheme

Uri\Rfc3986\Uri::getScheme
