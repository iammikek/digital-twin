<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getfragment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getFragment

Retrieve the normalized fragment component

# Description

    string Uri\Rfc3986\Uri::getFragment()

Retrieves the normalized fragment component.

# Parameters

# Return Values

Returns the normalized fragment component as a `string` if the fragment component exists, `null` is returned otherwise.

# Examples

<div id="uri-rfc3986-uri.getfragment.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getFragment basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com#foo=bar");

echo $uri->getFragment();
?>

   
```

    foo=bar

       

</div>

# See Also

Uri\Rfc3986\Uri::getRawFragment

Uri\Rfc3986\Uri::withFragment

Uri\WhatWg\Url::getFragment
