<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/next.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::next

Advance to next entry

# Description

    void Yaf_Config_Simple::next()

Moves the internal iterator to the next configuration entry.

# Parameters

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::next example

</div>

```
<?php
$config = new Yaf_Config_Simple([
    'application' => ['name' => 'MyApp'],
    'database'    => ['host' => 'localhost'],
]);

$config->rewind();
echo $config->key(), "\n";

$config->next();
echo $config->key(), "\n";

$config->next(); // past the last entry
var_dump($config->valid());
?>

   
```

    application
    database
    bool(false)

       

</div>

# See Also

Yaf_Config_Simple::current

Yaf_Config_Simple::key

Yaf_Config_Simple::rewind

Yaf_Config_Simple::valid
