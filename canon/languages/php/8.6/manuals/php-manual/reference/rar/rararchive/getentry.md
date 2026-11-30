<!-- Source: PHP Documentation, php/doc-en, reference/rar/rararchive/getentry.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarArchive::getEntry

rar_entry_get

Get entry object from the RAR archive

# Description

(method):

    RarEntry RarArchive::getEntry(string $entryname)

:

    RarEntry rar_entry_get(RarArchive $rarfile, string $entryname)

Get entry object (file or directory) from the RAR archive.

> [!NOTE]
> You can also get entry objects using RarArchive::getEntries.
>
> Note that a RAR archive can have multiple entries with the same name; this method will retrieve only the first.

# Parameters

`rarfile`  
A `RarArchive` object, opened with `rar_open`.

`entryname`  
Path to the entry within the RAR archive.

> [!NOTE]
> The path must be the same returned by RarEntry::getName.

# Return Values

Returns the matching `RarEntry` object .

# Examples

<div class="example">

<div class="title">

</div>

```
<?php
$rar_arch = RarArchive::open('solid.rar');
if ($rar_arch === FALSE)
    die("Could not open RAR archive.");
$rar_entry = $rar_arch->getEntry('tese.txt');
if ($rar_entry === FALSE)
    die("Could not get such entry");
echo get_class($rar_entry)."\n";
echo $rar_entry;
$rar_arch->close();
?>

    
```

    RarEntry
    RarEntry for file "tese.txt" (23b93a7a)

       

</div>

<div class="example">

<div class="title">

</div>

```
<?php
$rar_arch = rar_open('solid.rar');
if ($rar_arch === FALSE)
    die("Could not open RAR archive.");
$rar_entry = rar_entry_get($rar_arch, 'tese.txt');
if ($rar_entry === FALSE)
    die("Could not get such entry");
echo get_class($rar_entry)."\n";
echo $rar_entry;
rar_close($rar_arch);
?>

    
```

</div>

# See Also

RarArchive::getEntries

rar://

wrapper
