<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/withfragment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::withFragment

Modify the fragment component

# Description

    static Uri\WhatWg\Url::withFragment(string $fragment)

Creates a new URL and modifies its fragment component.

# Parameters

`fragment`  
New fragment component.

# Return Values

The modified `Uri\WhatWg\Url` instance.

# Errors/Exceptions

# Examples

<div id="uri-whatwg-url.withfragment.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::withFragment basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com/#foo");
$url = $url->withFragment("bar");

echo $url->getFragment();
?>

   
```

    bar

       

</div>

# See Also

Uri\WhatWg\Url::getFragment

Uri\Rfc3986\Uri::withFragment
