<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::rewind

Reset iterator to first entry

# Description

    void Yaf_Config_Simple::rewind()

Rewinds the internal iterator to the first configuration entry.

# Parameters

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::rewind example

</div>

```
<?php
$config = new Yaf_Config_Simple([
    'application' => ['name' => 'MyApp'],
    'database'    => ['host' => 'localhost'],
]);

$config->next();
echo $config->key(), "\n";

$config->rewind();
echo $config->key(), "\n";
?>

   
```

    database
    application

       

</div>

# See Also

Yaf_Config_Simple::current

Yaf_Config_Simple::key

Yaf_Config_Simple::next

Yaf_Config_Simple::valid
