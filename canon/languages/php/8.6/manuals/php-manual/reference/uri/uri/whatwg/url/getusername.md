<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/getusername.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::getUsername

Retrieve the username component

# Description

    string Uri\WhatWg\Url::getUsername()

Retrieves the username component.

# Parameters

# Return Values

Returns the username component as a `string` if the username component exists, `null` is returned otherwise.

# Examples

<div id="uri-whatwg-url.getusername.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::getUsername basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://username:password@example.com");

echo $url->getUsername();
?>

   
```

    username

       

</div>

# See Also

Uri\WhatWg\Url::withUsername

Uri\Rfc3986\Uri::getRawUsername

Uri\Rfc3986\Uri::getUsername
