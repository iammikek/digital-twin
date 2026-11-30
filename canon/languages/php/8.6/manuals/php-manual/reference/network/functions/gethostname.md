<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/gethostname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gethostname

Gets the host name

# Description

    string gethostname()

`gethostname` gets the standard host name for the local machine.

# Parameters

# Return Values

Returns a string with the hostname on success, otherwise `false` is returned.

# Examples

<div class="example">

<div class="title">

A simple `gethostname` example

</div>

```
<?php
echo gethostname(); // may output e.g,: sandie
?>

    
```

</div>

# See Also

`gethostbyname`, `gethostbyaddr`, `php_uname`
