<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/getfragment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::getFragment

Retrieve the fragment component

# Description

    string Uri\WhatWg\Url::getFragment()

Retrieves the fragment component.

# Parameters

# Return Values

Returns the fragment component as a `string` if the fragment component exists, `null` is returned otherwise.

# Examples

<div id="uri-whatwg-url.getfragment.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::getFragment basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://example.com#foo");

echo $url->getFragment();
?>

   
```

    foo

       

</div>

# See Also

Uri\WhatWg\Url::withFragment

Uri\Rfc3986\Uri::getRawFragment

Uri\Rfc3986\Uri::getFragment
