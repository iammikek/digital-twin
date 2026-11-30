<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/getpassword.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::getPassword

Retrieve the password component

# Description

    string Uri\WhatWg\Url::getPassword()

Retrieves the password component.

# Parameters

# Return Values

Returns the password component as a `string` if the password component exists, `null` is returned otherwise.

# Examples

<div id="uri-whatwg-url.getpassword.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::getPassword basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://user:password@example.com");

echo $url->getPassword();
?>

   
```

    password

       

</div>

# See Also

Uri\WhatWg\Url::withPassword

Uri\Rfc3986\Uri::getRawPassword

Uri\Rfc3986\Uri::getPassword
