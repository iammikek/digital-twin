<!-- Source: PHP Documentation, php/doc-en, reference/rar/rararchive/issolid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarArchive::isSolid

rar_solid_is

Check whether the RAR archive is solid

# Description

(method):

    bool RarArchive::isSolid()

:

    bool rar_solid_is(RarArchive $rarfile)

Check whether the RAR archive is solid. Individual file extraction is slower on solid archives.

# Parameters

`rarfile`  
A `RarArchive` object, opened with `rar_open`.

# Return Values

Returns `true` if the archive is solid, `false` otherwise.

# Examples

<div class="example">

<div class="title">

</div>

```
<?php
$arch1 = RarArchive::open("store_method.rar");
$arch2 = RarArchive::open("solid.rar");
echo "$arch1: " . ($arch1->isSolid()?'yes':'no') ."\n";
echo "$arch2: " . ($arch2->isSolid()?'yes':'no') . "\n";
?>

    
```

    RAR Archive "C:\php_rar\trunk\tests\store_method.rar": no
    RAR Archive "C:\php_rar\trunk\tests\solid.rar": yes

       

</div>

<div class="example">

<div class="title">

</div>

```
<?php
$arch1 = rar_open("store_method.rar");
$arch2 = rar_open("solid.rar");
echo "$arch1: " . (rar_solid_is($arch1)?'yes':'no') ."\n";
echo "$arch2: " . (rar_solid_is($arch2)?'yes':'no') . "\n";
?>

    
```

</div>
