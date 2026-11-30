<!-- Source: PHP Documentation, php/doc-en, reference/rar/rararchive/getentries.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarArchive::getEntries

rar_list

Get full list of entries from the RAR archive

# Description

(method):

    array RarArchive::getEntries()

:

    array rar_list(RarArchive $rarfile)

Get entries list (files and directories) from the RAR archive.

> [!NOTE]
> If the archive has entries with the same name, this method, together with `RarArchive` `foreach` iteration and array-like access with numeric indexes, are the only ones to access all the entries (i.e., RarArchive::getEntry and the [ `rar://` wrapper](#wrappers.rar) are insufficient).

# Parameters

`rarfile`  
A `RarArchive` object, opened with `rar_open`.

# Return Values

`rar_list` returns array of `RarEntry` objects .

# Changelog

| Version | Description |
|----|----|
| PECL rar 3.0.0 | Support for RAR archives with repeated entry names is no longer defective. |

# Examples

<div class="example">

<div class="title">

</div>

```
<?php
$rar_arch = RarArchive::open('solid.rar');
if ($rar_arch === FALSE)
    die("Could not open RAR archive.");

$rar_entries = $rar_arch->getEntries();
if ($rar_entries === FALSE)
    die("Could not retrieve entries.");

echo "Found " . count($rar_entries) . " entries.\n";

foreach ($rar_entries as $e) {
    echo $e;
    echo "\n";
}
$rar_arch->close();
?>

    
```

    Found 2 entries.
    RarEntry for file "tese.txt" (23b93a7a)
    RarEntry for file "unrardll.txt" (2ed64b6e)

       

</div>

<div class="example">

<div class="title">

</div>

```
<?php
$rar_arch = rar_open('solid.rar');
if ($rar_arch === FALSE)
    die("Could not open RAR archive.");

$rar_entries = rar_list($rar_arch);
if ($rar_entries === FALSE)
    die("Could retrieve entries.");

echo "Found " . count($rar_entries) . " entries.\n";

foreach ($rar_entries as $e) {
    echo $e;
    echo "\n";
}
rar_close($rar_arch);
?>

    
```

</div>

# See Also

RarArchive::getEntry

rar://

wrapper
