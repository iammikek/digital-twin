<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/withusername.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::withUsername

Modify the username component

# Description

    static Uri\WhatWg\Url::withUsername(string $username)

Creates a new URL and modifies its username component.

# Parameters

`username`  
New username component.

# Return Values

The modified `Uri\WhatWg\Url` instance.

# Errors/Exceptions

# Examples

<div id="uri-whatwg-url.withusername.example.basic" class="example">

<div class="title">

Uri\WhatWg\Url::withUsername basic example

</div>

```
<?php
$url = new \Uri\WhatWg\Url("https://user:password@example.com");
$url = $url->withUsername("usr");

echo $url->getUsername();
?>

   
```

    usr

       

</div>

# See Also

Uri\WhatWg\Url::getUsername

Uri\WhatWg\Url::getPassword

Uri\Rfc3986\Uri::withUserInfo
