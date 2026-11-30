<!-- Source: PHP Documentation, php/doc-en, reference/rar/rararchive/getcomment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarArchive::getComment

rar_comment_get

Get comment text from the RAR archive

# Description

(method):

    string RarArchive::getComment()

:

    string rar_comment_get(RarArchive $rarfile)

Get the (global) comment stored in the RAR archive. It may be up to 64 KiB long.

> [!NOTE]
> This extension does not support comments at the entry level.

# Parameters

`rarfile`  
A `RarArchive` object, opened with `rar_open`.

# Return Values

Returns the comment or `null` if there is none.

> [!NOTE]
> RAR has currently no support for unicode comments. The encoding of the result of this function is not specified, but it will probably be Windows-1252.

# Examples

<div class="example">

<div class="title">

</div>

```
<?php
$rar_arch = RarArchive::open('commented.rar');
echo $rar_arch->getComment();
?>

    
```

    This is the comment of the file commented.rar.

       

</div>

<div class="example">

<div class="title">

</div>

```
<?php
$rar_arch = rar_open('commented.rar');
echo rar_comment_get($rar_arch);
?>

    
```

</div>
