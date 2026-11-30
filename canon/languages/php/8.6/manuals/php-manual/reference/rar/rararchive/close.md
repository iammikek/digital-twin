<!-- Source: PHP Documentation, php/doc-en, reference/rar/rararchive/close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarArchive::close

rar_close

Close RAR archive and free all resources

# Description

(method):

    bool RarArchive::close()

:

    bool rar_close(RarArchive $rarfile)

Close RAR archive and free all allocated resources.

# Parameters

`rarfile`  
A `RarArchive` object, opened with `rar_open`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| PECL rar 2.0.0 | The RAR entries returned by RarArchive::getEntry and RarArchive::getEntries are now invalidated when calling this method. This means that all instance methods called for such entries and not guaranteed to succeed. |

# Examples

<div class="example">

<div class="title">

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

<div class="example">

<div class="title">

</div>

```
<?php
$rar_arch = rar_open('latest_winrar.rar');
echo $rar_arch."\n";
rar_close($rar_arch);
echo $rar_arch."\n";
?>

    
```

</div>
