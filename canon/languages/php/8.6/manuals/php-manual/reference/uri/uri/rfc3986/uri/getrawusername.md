<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getrawusername.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getRawUsername

Retrieve the raw username

# Description

    string Uri\Rfc3986\Uri::getRawUsername()

Retrieves the raw (non-normalized) username part (the text before the first `:` character) from userinfo component.

# Parameters

# Return Values

Returns the raw username as a `string` if the userinfo component exists, `null` is returned otherwise.

# Examples

<div id="uri-rfc3986-uri.getrawusername.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getRawUsername basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://user:password@example.com");

echo $uri->getRawUsername();
?>

   
```

    user

       

</div>

# See Also

Uri\Rfc3986\Uri::getRawUserInfo

Uri\Rfc3986\Uri::getUserInfo

Uri\Rfc3986\Uri::withUserInfo

Uri\WhatWg\Url::getUsername
