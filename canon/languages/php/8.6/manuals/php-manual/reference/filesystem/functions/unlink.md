<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/unlink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

unlink

Deletes a file

# Description

    bool unlink(string $filename, [resource $context = null])

Deletes `filename`. Similar to the Unix C unlink() function. An `E_WARNING` level error will be generated on failure.

# Parameters

`filename`  
Path to the file.

If the file is a symlink, the symlink will be deleted. On Windows, to delete a symlink to a directory, `rmdir` has to be used instead.

`context`  

# Return Values

# Changelog

| Version | Description |
|----|----|
| 7.3.0 | On Windows, it is now possible to `unlink` files with handles in use, while formerly that would fail. However, it is still not possible to re-create the unlinked file, until all handles to it have been closed. |

# Examples

<div class="example">

<div class="title">

Basic `unlink` usage

</div>

```
<?php
$fh = fopen('test.html', 'a');
fwrite($fh, '<h1>Hello world!</h1>');
fclose($fh);

unlink('test.html');
?>

    
```

</div>

# See Also

`rmdir`
