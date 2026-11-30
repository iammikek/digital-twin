<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getarchiveflag.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getArchiveFlag

Returns the value of a Zip archive global flag

# Description

    int ZipArchive::getArchiveFlag(int $flag, [int $flags = 0])

Returns a Zip archive global flag value.

# Parameters

`flag`  
The global flag to retrieve, among `AFL_*` constants:

- `ZipArchive::AFL_RDONLY`

- `ZipArchive::AFL_IS_TORRENTZIP`

- `ZipArchive::AFL_WANT_TORRENTZIP`

- `ZipArchive::AFL_CREATE_OR_KEEP_FILE_FOR_EMPTY_ARCHIVE`

`flags`  
If `flags` is set to `ZipArchive::FL_UNCHANGED`, the original unchanged flag is returned.

# Return Values

Returns 1 if flag is set for archive, 0 if not, and -1 if an error occurred.

> [!WARNING]
> Both `1` and `-1` are [truthy](#language.types.boolean.casting), so a plain truth test treats an error as the flag being set. The result must be compared strictly against `1`.

# Examples

<div class="example">

<div class="title">

Test if archive is a torrentzip format

</div>

```
<?php

$zip = new ZipArchive();
$res = $zip->open('test.zip');

if ($res === true) {
    var_dump($zip->getArchiveFlag(ZipArchive::AFL_IS_TORRENTZIP));
} else {
    echo 'Failed, code: ' . $res;
}

?>

   
```

</div>

# See Also

ZipArchive::setArchiveFlag
