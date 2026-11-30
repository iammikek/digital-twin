<!-- Source: PHP Documentation, php/doc-en, reference/rar/rarentry/getversion.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarEntry::getVersion

Get minimum version of RAR program required to unpack the entry

# Description

    int RarEntry::getVersion()

Returns minimum version of RAR program (e.g. WinRAR) required to unpack the entry. It is encoded as 10 \* major version + minor version.

# Parameters

# Return Values

Returns the version or `false` on error.

# Examples

<div class="example">

<div class="title">

RarEntry::getVersion example

</div>

```
<?php

$rar_file = rar_open('example.rar') or die("Failed to open Rar archive");

$entry = rar_entry_get($rar_file, 'Dir/file.txt') or die("Failed to find such entry");

echo "Rar version required for unpacking: " . $entry->getVersion();

?>

   
```

</div>
