<!-- Source: PHP Documentation, php/doc-en, reference/rar/rarentry/getmethod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarEntry::getMethod

Get pack method of the entry

# Description

    int RarEntry::getMethod()

RarEntry::getMethod returns number of the method used when adding current archive entry.

# Parameters

# Return Values

Returns the method number or `false` on error.

# Examples

<div class="example">

<div class="title">

RarEntry::getMethod example

</div>

```
<?php

$rar_file = rar_open('example.rar') or die("Failed to open Rar archive");

$entry = rar_entry_get($rar_file, 'Dir/file.txt') or die("Failed to find such entry");

echo "Method number: " . $entry->getMethod();

?>

   
```

</div>
