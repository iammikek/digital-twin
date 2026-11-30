<!-- Source: PHP Documentation, php/doc-en, reference/dba/functions/dba-handlers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dba_handlers

List all the handlers available

# Description

    array dba_handlers([bool $full_info = false])

`dba_handlers` list all the handlers supported by this extension.

# Parameters

`full_info`  
Turns on/off full information display in the result.

# Return Values

Returns an array of database handlers. If `full_info` is set to `true`, the array will be associative with the handlers names as keys, and their version information as value. Otherwise, the result will be an indexed array of handlers names.

> [!NOTE]
> When the internal cdb library is used you will see `cdb` and `cdb_make`.

# Examples

<div class="example">

<div class="title">

`dba_handlers` Example

</div>

```
<?php

echo "Available DBA handlers:\n";
foreach (dba_handlers(true) as $handler_name => $handler_version) {
  // clean the versions
  $handler_version = str_replace('$', '', $handler_version);
  echo " - $handler_name: $handler_version\n";
}

?>

   
```

    Available DBA handlers:
     - cdb: 0.75, Id: e694d6a6eb12f2bbad27f8ec7ebf3788257532d9
     - cdb_make: 0.75, Id: 570e3625b0cea5c29455cecf40fdfd491c0eb3c6
     - inifile: 1.0, Id: 4dc687ea6681ffc42006a5fa64ac97f828c52ce1
     - flatfile: 1.0, Id: a68fed7e38c4318d938b19f5644d9962fe0beb49

       

</div>
