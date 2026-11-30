<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/equals.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::equals

Check if two URLs are equivalent

# Description

    bool Uri\WhatWg\Url::equals(Uri\WhatWg\Url $url, [Uri\UriComparisonMode $comparisonMode = Uri\UriComparisonMode::ExcludeFragment])

Checks if two URLs are equivalent.

# Parameters

`url`  
URL to compare the current URL against.

`comparisonMode`  
Whether the fragment component is taken into account of the comparison (`Uri\UriComparisonMode::IncludeFragment`) or not (`Uri\UriComparisonMode::ExcludeFragment`). By default, the fragment is excluded.

# Return Values

Returns `true` if the two URLs are equivalent, or `false` otherwise.

# Examples

<div id="uri-whatwg-url.equals.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::equals basic example

</div>

```
<?php
$url1 = new \Uri\WhatWg\Url("https://example.com");
$url2 = new \Uri\WhatWg\Url("HTTPS://example.com");

var_dump($url1->equals($url2));
?>

   
```

    bool(true)

       

</div>

# See Also

Uri\Rfc3986\Uri::equals
