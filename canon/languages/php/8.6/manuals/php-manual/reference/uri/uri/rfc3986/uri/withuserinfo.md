<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/withuserinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::withUserInfo

Modify the userinfo component

# Description

    static Uri\Rfc3986\Uri::withUserInfo(string $userinfo)

Creates a new URI and modifies its userinfo component.

# Parameters

`userinfo`  
New userinfo component.

# Return Values

The modified `Uri\Rfc3986\Uri` instance.

# Errors/Exceptions

# Examples

<div id="uri-rfc3986-uri.withuserinfo.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::withUserInfo basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://user:password@example.com");
$uri = $uri->withUserInfo("userinfo");

echo $uri->getUserInfo();
?>

   
```

    userinfo

       

</div>

# See Also

Uri\Rfc3986\Uri::getRawUserInfo

Uri\Rfc3986\Uri::getUserInfo

Uri\Rfc3986\Uri::getRawUsername

Uri\Rfc3986\Uri::getUsername

Uri\Rfc3986\Uri::getRawPassword

Uri\Rfc3986\Uri::getPassword

Uri\WhatWg\Url::withUsername

Uri\WhatWg\Url::withPassword
