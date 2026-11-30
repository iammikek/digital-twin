<!-- Source: PHP Documentation, php/doc-en, reference/rar/rararchive/setallowbroken.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarArchive::setAllowBroken

Whether opening broken archives is allowed

# Description

(method):

    bool RarArchive::setAllowBroken(bool $allow_broken)

:

    bool rar_allow_broken_set(RarArchive $rarfile, bool $allow_broken)

This method defines whether broken archives can be read or all the operations that attempt to extract the archive entries will fail. Broken archives are archives for which no error is detected when the file is opened but an error occurs when reading the entries.

# Parameters

`rarfile`  
A `RarArchive` object, opened with `rar_open`.

`allow_broken`  
Whether to allow reading broken files (`true`) or not (`false`).

# Return Values

Returns `true` . It will only fail if the file has already been closed.

# Examples

<div class="example">

<div class="title">

</div>

```
<?php
function retnull() { return null; }
$file = dirname(__FILE__) . "/multi_broken.part1.rar";
/* Third argument omits "volume not found" message */
$a = RarArchive::open($file, null, 'retnull');
$a->setAllowBroken(true);
foreach ($a->getEntries() as $e) {
    echo "$e\n";
}
var_dump(count($a));
?>

    
```

    RarEntry for file "file1.txt" (52b28202)
    int(1)

       

</div>

<div class="example">

<div class="title">

</div>

```
<?php
function retnull() { return null; }
$file = dirname(__FILE__) . "/multi_broken.part1.rar";
/* Third argument omits "volume not found" message */
$a = rar_open($file, null, 'retnull');
rar_allow_broken_set($a, true);
foreach (rar_list($a) as $e) {
    echo "$e\n";
}
var_dump(count($a));
?>

    
```

</div>

# See Also

RarArchive::isBroken
