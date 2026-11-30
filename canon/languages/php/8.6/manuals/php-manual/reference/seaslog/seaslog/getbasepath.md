<!-- Source: PHP Documentation, php/doc-en, reference/seaslog/seaslog/getbasepath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeasLog::getBasePath

Get SeasLog base path.

# Description

    string Seaslog::getBasePath()

Use the Function SeasLog::getBasePath will get the value of [seaslog.default_basepath](#ini.seaslog.default-basepath) what configured in php.ini(seaslog.ini).

If you use Seaslog::setBasePath, will change the result.

# Parameters

# Return Values

Return [seaslog.default_basepath](#ini.seaslog.default-basepath) as string.

# Examples

<div class="example">

<div class="title">

SeasLog::getBasePath example

</div>

```
<?php

var_dump(SeasLog::getBasePath());

?>

   
```

    string(12) "/var/log/www"

       

</div>
