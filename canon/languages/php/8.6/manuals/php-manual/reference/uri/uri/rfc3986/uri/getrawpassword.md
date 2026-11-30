<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/getrawpassword.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::getRawPassword

Retrieve the raw password

# Description

    string Uri\Rfc3986\Uri::getRawPassword()

Retrieves the raw (non-normalized) password part (the text after the first `:` character) from the userinfo component.

# Parameters

# Return Values

Returns the raw password as a `string` if the userinfo component contains a `:` character. An empty string is returned when the userinfo component doesn't contain a `:` character. `null` is returned when the userinfo component doesn't exist.

# Examples

<div id="uri-rfc3986-uri.getrawpassword.example.basic" class="example">

<div class="title">

Uri\Rfc3986\Uri::getRawPassword basic example

</div>

```
<?php
$uri = new \Uri\Rfc3986\Uri("https://user:password@example.com");

echo $uri->getRawPassword();
?>

   
```

    password

       

</div>

# See Also

Uri\Rfc3986\Uri::getPassword

Uri\Rfc3986\Uri::withUserInfo

Uri\WhatWg\Url::getPassword
