<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/locatename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::locateName

Returns the index of the entry in the archive

# Description

    int ZipArchive::locateName(string $name, [int $flags = 0])

Locates an entry using its name.

# Parameters

`name`  
The name of the entry to look up

`flags`  
The flags are specified by ORing the following values, or 0 for none of them.

- `ZipArchive::FL_NOCASE`

- `ZipArchive::FL_NODIR`

# Return Values

Returns the index of the entry on success.

# Examples

<div class="example">

<div class="title">

Create an archive and then use it with `ZipArchive::locateName`

</div>

```
<?php
$file = 'testlocate.zip';

$zip = new ZipArchive;
if ($zip->open($file, ZipArchive::CREATE) !== TRUE) {
    exit('failed');
}

$zip->addFromString('entry1.txt', 'entry #1');
$zip->addFromString('entry2.txt', 'entry #2');
$zip->addFromString('dir/entry2d.txt', 'entry #2');

if ($zip->status !== ZipArchive::ER_OK) {
    echo "failed to write zip\n";
}
$zip->close();

if ($zip->open($file) !== TRUE) {
    exit('failed');
}

echo $zip->locateName('entry1.txt') . "\n";
echo $zip->locateName('eNtry2.txt') . "\n";
echo $zip->locateName('eNtry2.txt', ZipArchive::FL_NOCASE) . "\n";
echo $zip->locateName('enTRy2d.txt', ZipArchive::FL_NOCASE|ZipArchive::FL_NODIR) . "\n";
$zip->close();

?>

     
```

</div>

    0

    1
    2
