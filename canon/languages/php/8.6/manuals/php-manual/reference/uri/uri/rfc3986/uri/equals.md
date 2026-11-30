<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/equals.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::equals

Check if two URIs are equivalent

# Description

    bool Uri\Rfc3986\Uri::equals(Uri\Rfc3986\Uri $uri, [Uri\UriComparisonMode $comparisonMode = Uri\UriComparisonMode::ExcludeFragment])

Checks if two URIs are equivalent.

# Parameters

`uri`  
URI to compare the current URI against.

`comparisonMode`  
Whether the fragment component is taken into account of the comparison (`Uri\UriComparisonMode::IncludeFragment`) or not (`Uri\UriComparisonMode::ExcludeFragment`). By default, the fragment is excluded.

# Return Values

Returns `true` if the two URIs are equivalent, or `false` otherwise.

# Examples

<div id="uri-rfc3986-uri.equals.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::equals basic example

</div>

```
<?php
$uri1 = new \Uri\Rfc3986\Uri("https://example.com");
$uri2 = new \Uri\Rfc3986\Uri("HTTPS://example.com");

var_dump($uri1->equals($uri2));
?>

   
```

    bool(true)

       

</div>

# See Also

Uri\WhatWg\Url::equals
