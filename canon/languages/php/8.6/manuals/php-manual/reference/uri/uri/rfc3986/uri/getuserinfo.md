<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getuserinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getUserInfo

Retrieve the normalized userinfo component

# Description

    string Uri\Rfc3986\Uri::getUserInfo()

Retrieves the normalized userinfo component.

# Parameters

# Return Values

Returns the normalized userinfo component as a `string` if the userinfo component exists, `null` is returned otherwise.

# Examples

<div id="uri-rfc3986-uri.getuserinfo.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getUserInfo basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://user:password@example.com");

echo $uri->getUserInfo();
?>

   
```

    user:password

       

</div>

# See Also

Uri\Rfc3986\Uri::getRawUserInfo

Uri\Rfc3986\Uri::getRawUsername

Uri\Rfc3986\Uri::getUsername

Uri\Rfc3986\Uri::getRawPassword

Uri\Rfc3986\Uri::getPassword

Uri\Rfc3986\Uri::withUserInfo

Uri\WhatWg\Url::getUsername

Uri\WhatWg\Url::getPassword
