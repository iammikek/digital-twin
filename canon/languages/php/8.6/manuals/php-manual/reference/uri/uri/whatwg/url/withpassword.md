<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/withpassword.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::withPassword

Modify the password component

# Description

    static Uri\WhatWg\Url::withPassword(string $password)

Creates a new URL and modifies its password component.

# Parameters

`password`  
New password component.

# Return Values

The modified `Uri\WhatWg\Url` instance.

# Errors/Exceptions

# Examples

<div id="uri-whatwg-url.withpassword.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::withPassword basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://user:password@example.com");
$url = $url->withPassword("pass");

echo $url->getPassword();
?>

   
```

    pass

       

</div>

# See Also

Uri\WhatWg\Url::getPassword

Uri\WhatWg\Url::getUsername

Uri\Rfc3986\Uri::withUserInfo
