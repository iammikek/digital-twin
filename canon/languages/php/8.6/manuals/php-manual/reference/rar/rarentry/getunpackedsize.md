<!-- Source: PHP Documentation, php/doc-en, reference/rar/rarentry/getunpackedsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarEntry::getUnpackedSize

Get unpacked size of the entry

# Description

    int RarEntry::getUnpackedSize()

Get unpacked size of the archive entry.

> [!NOTE]
> Note that on platforms with 32-bit longs (that includes Windows x64), the maximum size returned is capped at 2 GiB. Check the constant `PHP_INT_MAX`.

# Parameters

# Return Values

Returns the unpacked size, or `false` on error.

# Changelog

| Version | Description |
|----|----|
| PECL rar 2.0.0 | This method now returns correct values of unpacked sizes bigger than 2 GiB on platforms with 64-bit `int`s and never returns negative values on other platforms. |

# Return Values

<div class="example">

<div class="title">

RarEntry::getUnpackedSize example

</div>

```
<?php

$rar_file = rar_open('example.rar') or die("Failed to open Rar archive");

$entry = rar_entry_get($rar_file, 'Dir/file.txt') or die("Failed to find such entry");

echo "Unpacked size of " . $entry->getName() . " = " . $entry->getUnpackedSize() . " bytes";

?>

   
```

</div>
