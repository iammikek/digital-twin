<!-- Source: PHP Documentation, php/doc-en, reference/apache/functions/apache-get-version.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apache_get_version

Fetch Apache version

# Description

    string apache_get_version()

Fetch the Apache version.

# Parameters

# Return Values

Returns the Apache version on success.

# Examples

<div class="example">

<div class="title">

`apache_get_version` example

</div>

```
<?php
$version = apache_get_version();
echo "$version\n";
?>

    
```

    Apache/1.3.29 (Unix) PHP/4.3.4 

        

</div>

# See Also

`phpinfo`
