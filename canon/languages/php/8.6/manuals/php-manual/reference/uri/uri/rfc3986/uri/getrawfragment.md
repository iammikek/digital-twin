<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getrawfragment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getRawFragment

Retrieve the raw fragment component

# Description

    string Uri\Rfc3986\Uri::getRawFragment()

Retrieves the raw (non-normalized) fragment component.

# Parameters

# Return Values

Returns the raw fragment component as a `string` if the fragment component exists, `null` is returned otherwise.

# Examples

<div id="uri-rfc3986-uri.getrawfragment.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getRawFragment basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://example.com#foo=bar");

echo $uri->getRawFragment();
?>

   
```

    foo=bar

       

</div>

# See Also

Uri\Rfc3986\Uri::getFragment

Uri\Rfc3986\Uri::withFragment

Uri\WhatWg\Url::getFragment
