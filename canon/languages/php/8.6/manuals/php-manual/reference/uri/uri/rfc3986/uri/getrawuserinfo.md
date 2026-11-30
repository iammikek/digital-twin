<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getrawuserinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getRawUserInfo

Retrieve the raw userinfo component

# Description

    string Uri\Rfc3986\Uri::getRawUserInfo()

Retrieves the raw (non-normalized) userinfo component.

# Parameters

# Return Values

Returns the raw userinfo component as a `string` if the userinfo component exists, `null` is returned otherwise.

# Examples

<div id="uri-rfc3986-uri.getrawuserinfo.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getRawUserInfo basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://user:password@example.com");

echo $uri->getRawUserInfo();
?>

   
```

    user:password

       

</div>

# See Also

Uri\Rfc3986\Uri::getUserInfo

Uri\Rfc3986\Uri::getUsername

Uri\Rfc3986\Uri::getPassword

Uri\Rfc3986\Uri::withUserInfo

Uri\WhatWg\Url::getUsername

Uri\WhatWg\Url::getPassword
