<!-- Source: PHP Documentation, php/doc-en, reference/rar/rarentry/gethostos.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarEntry::getHostOs

Get entry host OS

# Description

    int RarEntry::getHostOs()

Returns the code of the host OS of the archive entry.

# Parameters

# Return Values

Returns the code of the host OS, or `false` on error.

# Examples

<div class="example">

<div class="title">

RarEntry::getHostOs example (version \>= 2.0.0)

</div>

```
<?php

$rar_file = rar_open('example.rar') or die("Failed to open Rar archive");

$entry = rar_entry_get($rar_file, 'Dir/file.txt') or die("Failed to find such entry");

switch ($entry->getHostOs()) {
    case RarEntry::HOST_MSDOS:
        echo "MS-DOS\n";
        break;
    case RarEntry::HOST_OS2:
        echo "OS2\n";
        break;
    case RarEntry::HOST_WIN32:
        echo "Win32\n";
        break;
    case RarEntry::HOST_MACOS:
        echo "MacOS\n";
        break;
    case RarEntry::HOST_UNIX:
        echo "Unix/Linux\n";
        break;
    case RarEntry::HOST_BEOS:
        echo "BeOS\n";
        break;
}

?>

    
```

</div>

<div class="example">

<div class="title">

RarEntry::getHostOs example (version \<= 1.0.0)

</div>

```
<?php

$rar_file = rar_open('example.rar') or die("Failed to open Rar archive");

$entry = rar_entry_get($rar_file, 'Dir/file.txt') or die("Failed to find such entry");

switch ($entry->getHostOs()) {
    case RAR_HOST_MSDOS:
        echo "MS-DOS\n";
        break;
    case RAR_HOST_OS2:
        echo "OS2\n";
        break;
    case RAR_HOST_WIN32:
        echo "Win32\n";
        break;
    case RAR_HOST_MACOS:
        echo "MacOS\n";
        break;
    case RAR_HOST_UNIX:
        echo "Unix/Linux\n";
        break;
    case RAR_HOST_BEOS:
        echo "BeOS\n";
        break;
}

?>

    
```

</div>

# See Also

RarEntry::extract
