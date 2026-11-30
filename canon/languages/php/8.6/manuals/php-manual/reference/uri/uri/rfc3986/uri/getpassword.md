<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getpassword.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getPassword

Retrieve the normalized password

# Description

    string Uri\Rfc3986\Uri::getPassword()

Retrieves the normalized password part (the text after the first `:` character) from the userinfo component.

# Parameters

# Return Values

Returns the normalized password as a `string` if the userinfo component contains a `:` character. An empty string is returned when the userinfo component doesn't contain a `:` character. `null` is returned when the userinfo component doesn't exist.

# Examples

<div id="uri-rfc3986-uri.getpassword.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getPassword basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://user:password@example.com");

echo $uri->getPassword();
?>

   
```

    password

       

</div>

# See Also

Uri\Rfc3986\Uri::getRawPassword

Uri\Rfc3986\Uri::getRawUserInfo

Uri\Rfc3986\Uri::getUserInfo

Uri\Rfc3986\Uri::withPassword

Uri\WhatWg\Url::getPassword
