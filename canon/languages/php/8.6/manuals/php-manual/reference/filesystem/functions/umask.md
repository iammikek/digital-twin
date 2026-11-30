<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/umask.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

umask

Changes the current umask

# Description

    int umask([int $mask = null])

`umask` sets PHP's umask to `mask` & 0777 and returns the old umask. When PHP is being used as a server module, the umask is restored when each request is finished.

# Parameters

`mask`  
The new umask.

# Return Values

If `mask` is `null`, `umask` simply returns the current umask otherwise the old umask is returned.

# Changelog

| Version | Description             |
|---------|-------------------------|
| 8.0.0   | `mask` is nullable now. |

# Examples

<div class="example">

<div class="title">

`umask` example

</div>

```
<?php
$old = umask(0);
chmod("/path/some_dir/some_file.txt", 0755);
umask($old);

// Checking
if ($old != umask()) {
    die('An error occurred while changing back the umask');
}
?>

    
```

</div>

# Notes

> [!NOTE]
> Avoid using this function in multithreaded webservers. It is better to change the file permissions with `chmod` after creating the file. Using `umask` can lead to unexpected behavior of concurrently running scripts and the webserver itself because they all use the same umask.
