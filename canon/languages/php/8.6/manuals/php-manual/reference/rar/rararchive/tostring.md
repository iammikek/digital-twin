<!-- Source: PHP Documentation, php/doc-en, reference/rar/rararchive/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarArchive::\_\_toString

Get text representation

# Description

    string RarArchive::__toString()

Provides a string representation for this `RarArchive` object. It currently shows the full path name of the archive volume that was opened and whether the resource is valid or was already closed through a call to RarArchive::close.

This method may be used only for debugging purposes, as there are no guarantees as to which information the result contains or how it is formatted.

# Parameters

# Return Values

A textual representation of this `RarArchive` object. The content of this representation is unspecified.

# Examples

<div class="example">

<div class="title">

RarArchive::\_\_toString example

</div>

```
<?php
$rar_arch = RarArchive::open('latest_winrar.rar');
echo $rar_arch."\n";
$rar_arch->close();
echo $rar_arch."\n";
?>

   
```

    RAR Archive "D:\php_rar\trunk\tests\latest_winrar.rar"
    RAR Archive "D:\php_rar\trunk\tests\latest_winrar.rar" (closed)

       

</div>
