<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/withfragment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::withFragment

Modify the fragment component

# Description

    static Uri\Rfc3986\Uri::withFragment(string $fragment)

Creates a new URI and modifies its fragment component.

# Parameters

`fragment`  
New fragment component.

# Return Values

The modified `Uri\Rfc3986\Uri` instance.

# Errors/Exceptions

# Examples

<div id="uri-rfc3986-uri.withfragment.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::withFragment basic example

</div>

```
<?php

$uri = new \Uri\Rfc3986\Uri("https://example.com/#foo");
$uri = $uri->withFragment("bar");

echo $uri->getFragment();

   
```

    bar

       

</div>

# See Also

Uri\Rfc3986\Uri::getFragment

Uri\Rfc3986\Uri::getRawFragment

Uri\WhatWg\Url::withFragment
